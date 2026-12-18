"""Exercise the speech API with synthetic samples and no installed model runtime."""

from contextlib import nullcontext
import importlib.util
import io
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock

from fastapi.testclient import TestClient
import numpy as np
import pytest
import soundfile as sf


@pytest.mark.parametrize(('mode', 'directory', 'voice'), [
    ('nano', 'chatterbox', 'uk_female_samuel_nano'),
    ('turbo', 'chatterbox', 'uk_female_samuel'),
    ('omnivoice', 'omnivoice', 'british-female'),
    ('reverb', 'reverb', 'reverb_en_male_narrator_audition'),
])
def test_speech_api_with_model_double(monkeypatch, tmp_path, mode, directory, voice):
    monkeypatch.setenv('VOICES_DIR', str(tmp_path))
    monkeypatch.setenv('CHATTERBOX_NANO', '1' if mode == 'nano' else '0')
    monkeypatch.setenv('CHATTERBOX_MULTILINGUAL_V3', '0')
    monkeypatch.setenv('OMNIVOICE_DEVICE', 'cpu')
    monkeypatch.setenv('OMNIVOICE_DTYPE', 'float32')
    (tmp_path / f'{voice}.wav').touch()

    torch = ModuleType('torch')
    torch.cuda = SimpleNamespace(is_available=lambda: False)
    torch.version = SimpleNamespace(cuda=None)
    torch.__version__ = 'fixture'
    torch.float32 = object()
    torch.set_num_threads = Mock()
    torch.inference_mode = nullcontext
    monkeypatch.setitem(sys.modules, 'torch', torch)

    path = Path(__file__).resolve().parents[1] / directory / 'server.py'
    spec = importlib.util.spec_from_file_location(f'speech_fixture_{mode}', path)
    wrapper = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, wrapper)
    spec.loader.exec_module(wrapper)

    samples = np.array([0.125, -0.125, 0.25, -0.25], dtype=np.float32)
    model = Mock(sr=24000, sampling_rate=24000, sample_rate=24000)
    if directory == 'chatterbox':
        assert wrapper.NANO is (mode == 'nano')
        model.generate.return_value.detach.return_value.cpu.return_value.numpy.return_value = samples
        monkeypatch.setattr(wrapper, '_get_model', lambda: model)
    elif mode == 'omnivoice':
        model.generate.return_value = [samples]
        monkeypatch.setattr(wrapper, '_get_model', lambda: model)
    else:
        model.generate.return_value = samples
        monkeypatch.setattr(wrapper, 'load_model', lambda: (model, object()))

    with TestClient(wrapper.app) as client:
        assert client.get('/health').status_code == 200
        assert voice in {item['id'] for item in client.get('/v1/audio/voices').json()['voices']}
        assert '/v1/audio/speech' in client.get('/openapi.json').json()['paths']
        assert client.post('/v1/audio/speech', json={'voice': voice}).status_code == 422
        model.generate.assert_not_called()
        reply = client.post('/v1/audio/speech', json={
            'voice': voice, 'input': 'One fixture sentence.', 'response_format': 'wav',
        })
        assert reply.status_code == 200
        assert reply.headers['content-type'] == 'audio/wav'
        with sf.SoundFile(io.BytesIO(reply.content)) as wav:
            assert wav.samplerate == 24000
            np.testing.assert_array_equal(wav.read(dtype='float32'), samples)
    model.generate.assert_called_once()
