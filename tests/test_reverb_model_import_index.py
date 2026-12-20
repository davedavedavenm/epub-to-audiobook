from hashlib import sha256
import subprocess
import sys

import pytest

from reverb import freeze_transformers_models as freeze


@pytest.fixture
def import_utils(tmp_path, monkeypatch):
    models = tmp_path / "transformers_fixture" / "models"
    models.mkdir(parents=True)
    utils = models.with_name("utils")
    utils.mkdir()
    path = utils / "import_utils.py"
    source = """from functools import lru_cache

calls = []

def create_import_structure_from_path(path):
    calls.append(path)
    return {frozenset(): {"fixture": {"Config"}}}

def spread_import_structure(index):
    return index

@lru_cache
def define_import_structure(module_path, prefix=None):
""" + freeze.SCAN + """    if prefix is None:
        return spread_dict
    return {k: {f"{prefix}.{name}": exports for name, exports in v.items()} for k, v in spread_dict.items()}
"""
    path.write_bytes(source.encode())
    monkeypatch.setattr(freeze, "IMPORT_UTILS_SHA256", sha256(path.read_bytes()).hexdigest())
    return path


def check_index_in_new_process(import_utils, expected_scans):
    fixture_path = import_utils.parents[2]
    check = '''
from pathlib import Path
import sys

sys.path.insert(0, sys.argv[1])
from transformers_fixture.utils import import_utils as runtime

models = Path(runtime.__file__).parent.parent / "models"
assert runtime.define_import_structure(models, "models") == {frozenset(): {"models.fixture": {"Config"}}}
assert runtime.define_import_structure(str(models / "__init__.py")) == {frozenset(): {"fixture": {"Config"}}}
assert runtime.define_import_structure(str(models / "separate_family")) == {frozenset(): {"fixture": {"Config"}}}
assert len(runtime.calls) == int(sys.argv[2]), runtime.calls
'''
    return subprocess.run(
        [sys.executable, "-I", "-c", check, str(fixture_path), str(expected_scans)],
        capture_output=True, text=True, check=False,
    )


def test_precomputed_index_replaces_both_root_scans_and_rolls_back(import_utils):
    original = import_utils.read_bytes()
    source = freeze.pinned_source(freeze.VERSION, import_utils)
    baseline = check_index_in_new_process(import_utils, expected_scans=3)
    assert baseline.returncode == 0, baseline.stderr

    index = {frozenset(): {"fixture": {"Config"}}}
    sidecar = freeze.install_index(import_utils, source, index)
    for _ in range(2):
        started = check_index_in_new_process(import_utils, expected_scans=1)
        assert started.returncode == 0, started.stderr

    sidecar.unlink()
    denied = check_index_in_new_process(import_utils, expected_scans=1)
    assert denied.returncode != 0
    assert f"No module named 'transformers_fixture.utils.{freeze.INDEX_MODULE}'" in denied.stderr

    # Production rollback selects the preserved base image. Simulate restoring
    # the original package in a fresh process, including its scan path.
    import_utils.write_bytes(original)
    recovered = check_index_in_new_process(import_utils, expected_scans=3)
    assert recovered.returncode == 0, recovered.stderr
    assert import_utils.read_bytes() == original


def test_preparation_rejects_version_drift_and_changed_source(import_utils):
    original = import_utils.read_bytes()
    with pytest.raises(ValueError, match="Expected Transformers"):
        freeze.pinned_source("5.24.1", import_utils)
    assert import_utils.read_bytes() == original

    changed = original + b"\n# same version with changed source\n"
    import_utils.write_bytes(changed)
    with pytest.raises(ValueError, match="differs from the published wheel"):
        freeze.pinned_source(freeze.VERSION, import_utils)
    assert import_utils.read_bytes() == changed
    assert not import_utils.with_name(f"{freeze.INDEX_MODULE}.py").exists()
