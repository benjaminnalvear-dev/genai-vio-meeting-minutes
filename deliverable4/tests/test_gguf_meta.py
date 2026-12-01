"""El GGUF afinado conserva los metadatos del GGUF base de Ollama (tokenizador incluido) y solo
cambia los pesos."""
import numpy as np
import pytest

gguf = pytest.importorskip('gguf')

from ft_data.gguf_meta import adopt_base_metadata  # noqa: E402


def _write(path, pre, tensors, file_type):
    w = gguf.GGUFWriter(str(path), 'mistral3')
    w.add_file_type(file_type)
    w.add_string('tokenizer.ggml.pre', pre)
    w.add_uint32('mistral3.block_count', 1)
    for name, arr in tensors.items():
        w.add_tensor(name, arr)
    w.write_header_to_file()
    w.write_kv_data_to_file()
    w.write_tensors_to_file()
    w.close()


def _kv(path):
    r = gguf.GGUFReader(str(path))
    return {f.name: f.contents() for f in r.fields.values() if not f.name.startswith('GGUF.')}, r


def test_keeps_base_metadata_and_ft_weights(tmp_path):
    base_w = {'blk.0.attn_q.weight': np.zeros((4, 8), dtype=np.float16),
              'output_norm.weight': np.ones(8, dtype=np.float32)}
    ft_w = {'blk.0.attn_q.weight': np.full((4, 8), 0.5, dtype=np.float16),
            'output_norm.weight': np.ones(8, dtype=np.float32)}
    _write(tmp_path / 'base.gguf', 'default', base_w, file_type=15)
    _write(tmp_path / 'ft.gguf', 'tekken', ft_w, file_type=1)
    info = adopt_base_metadata(tmp_path / 'base.gguf', tmp_path / 'ft.gguf', tmp_path / 'out.gguf')
    kv, r = _kv(tmp_path / 'out.gguf')
    assert kv['tokenizer.ggml.pre'] == 'default'          # tokenizador de la base
    assert kv['general.file_type'] == 1                    # tipo real de los tensores (f16)
    assert kv['general.architecture'] == 'mistral3' and kv['mistral3.block_count'] == 1
    q = next(t for t in r.tensors if t.name == 'blk.0.attn_q.weight')
    assert float(np.asarray(q.data).mean()) == 0.5        # pesos del afinado
    assert info['tensors'] == 2 and info['changed_keys'] == {'tokenizer.ggml.pre': ['tekken', 'default']}


def test_rejects_different_tensor_sets(tmp_path):
    _write(tmp_path / 'base.gguf', 'default', {'a.weight': np.zeros(4, dtype=np.float32)}, 15)
    _write(tmp_path / 'ft.gguf', 'tekken', {'b.weight': np.zeros(4, dtype=np.float32)}, 1)
    with pytest.raises(ValueError, match='tensores'):
        adopt_base_metadata(tmp_path / 'base.gguf', tmp_path / 'ft.gguf', tmp_path / 'out.gguf')


def test_rejects_shape_mismatch(tmp_path):
    _write(tmp_path / 'base.gguf', 'default', {'a.weight': np.zeros(4, dtype=np.float32)}, 15)
    _write(tmp_path / 'ft.gguf', 'tekken', {'a.weight': np.zeros(8, dtype=np.float32)}, 1)
    with pytest.raises(ValueError, match='forma'):
        adopt_base_metadata(tmp_path / 'base.gguf', tmp_path / 'ft.gguf', tmp_path / 'out.gguf')
