"""Precompute the Transformers models import index in a disposable Reverb build."""

from hashlib import sha256
from importlib.metadata import distribution
from pathlib import Path
from py_compile import compile as compile_file

VERSION = "5.24.0"
# Published wheel: ff5ebedf9359f94bb63772b6380eba6e7104d010cbbb2cb82c788817ea7486f6
IMPORT_UTILS_SHA256 = "c652075858fde5a06f836912b379078e9f7923ad8a9fb33fda7990fda5f3fcee"
INDEX_MODULE = "_reverb_model_imports"
SCAN = """    import_structure = create_import_structure_from_path(module_path)
    spread_dict = spread_import_structure(import_structure)
"""
USE_INDEX = """    from pathlib import Path

    models = Path(__file__).parent.parent / "models"
    if Path(module_path) in (models, models / "__init__.py"):
        from ._reverb_model_imports import MODEL_IMPORTS

        spread_dict = {
            frozenset(backends): {name: set(exports) for name, exports in modules}
            for backends, modules in MODEL_IMPORTS
        }
    else:
        import_structure = create_import_structure_from_path(module_path)
        spread_dict = spread_import_structure(import_structure)
"""


def pinned_source(version, import_utils):
    if version != VERSION:
        raise ValueError(f"Expected Transformers {VERSION}, got {version}")
    source = import_utils.read_bytes()
    if sha256(source).hexdigest() != IMPORT_UTILS_SHA256:
        raise ValueError("Transformers import_utils.py differs from the published wheel")
    if import_utils.with_name(f"{INDEX_MODULE}.py").exists():
        raise ValueError("Precomputed import index already exists")
    return source.decode("utf-8")


def install_index(import_utils, source, index):
    if source.count(SCAN) != 1 or not index or not all(index.values()):
        raise ValueError("Expected exactly one import scan and a complete model index")
    # Keep upstream dictionary order for _LazyModule. Sort only sets.
    rows = tuple(
        (tuple(sorted(backends)), tuple((module, tuple(sorted(exports))) for module, exports in modules.items()))
        for backends, modules in index.items()
    )
    index_file = import_utils.with_name(f"{INDEX_MODULE}.py")
    with index_file.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(f"MODEL_IMPORTS = {rows!r}\n")
    import_utils.write_text(source.replace(SCAN, USE_INDEX), encoding="utf-8", newline="\n")
    for path in (import_utils, index_file):
        compile_file(str(path), doraise=True)
    return index_file


def main():
    package = distribution("transformers")
    import_utils = Path(package.locate_file("transformers/utils/import_utils.py")).resolve(strict=True)
    source = pinned_source(package.version, import_utils)

    # Validate and compute before writing anything. The two startup call sites
    # pass the directory and its initializer, respectively.
    from transformers.utils import import_utils as upstream

    if Path(upstream.__file__).resolve() != import_utils:
        raise ValueError("Imported Transformers differs from the verified installation")
    models = import_utils.parent.parent / "models"
    index = upstream.define_import_structure(models)
    if index != upstream.define_import_structure(str(models / "__init__.py")):
        raise ValueError("Transformers model directory and initializer produce different indexes")
    index_file = install_index(import_utils, source, index)
    print(f"Cached {sum(map(len, index.values()))} model import groups in {index_file.stat().st_size} bytes")


if __name__ == "__main__":
    main()
