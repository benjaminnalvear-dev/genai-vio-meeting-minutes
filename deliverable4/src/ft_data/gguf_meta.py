"""GGUF del modelo afinado con los metadatos exactos del GGUF base de Ollama.

El convertidor de llama.cpp escribe `tokenizer.ggml.pre = tekken`, mientras que el GGUF base de Ollama
usa `default`. Si se dejan así, la base y el afinado tokenizarían distinto en Ollama. Por eso se copian
todos los metadatos de la base (tokenizador, rope, plantilla, etc.) y del afinado solo se toman los
tensores, que deben tener los mismos nombres y formas. Sigue el patrón de
gguf-py/gguf/scripts/gguf_new_metadata.py.

Uso: python -m ft_data.gguf_meta <base.gguf> <ft-f16.gguf> <salida.gguf>
"""
from __future__ import annotations

import sys
from pathlib import Path


def _contents(field):
    try:
        return field.contents()
    except Exception:  # noqa: BLE001 - campos sin representación simple
        return None


def adopt_base_metadata(base_path: Path, ft_path: Path, out_path: Path) -> dict:
    import gguf
    base, ft = gguf.GGUFReader(str(base_path)), gguf.GGUFReader(str(ft_path))
    b_shapes = {t.name: tuple(int(x) for x in t.shape) for t in base.tensors}
    f_shapes = {t.name: tuple(int(x) for x in t.shape) for t in ft.tensors}
    # Los GGUF base recientes de Ollama traen también la torre de visión (v.*, mm.*). El afinado solo
    # cambia el modelo de lenguaje, así que esos tensores se copian sin cambios desde la base.
    missing = set(b_shapes) - set(f_shapes)
    extra = set(f_shapes) - set(b_shapes)
    if extra or any(not n.startswith(('v.', 'mm.')) for n in missing):
        raise ValueError(f'los tensores no coinciden: faltan {sorted(missing)[:5]}, sobran {sorted(extra)[:5]}')
    bad = [n for n in f_shapes if b_shapes[n] != f_shapes[n]]
    if bad:
        raise ValueError(f'distinta forma en {bad[:5]}: base {b_shapes[bad[0]]} vs afinado {f_shapes[bad[0]]}')

    arch = base.fields[gguf.Keys.General.ARCHITECTURE].contents()
    ft_fields = {f.name: _contents(f) for f in ft.fields.values()}
    writer = gguf.GGUFWriter(str(out_path), arch, endianess=base.endianess)
    changed = {}
    for field in base.fields.values():
        if field.name == gguf.Keys.General.ARCHITECTURE or field.name.startswith('GGUF.'):
            continue
        val_type = field.types[0]
        sub_type = field.types[-1] if val_type == gguf.GGUFValueType.ARRAY else None
        value = field.contents()
        if field.name == gguf.Keys.General.FILE_TYPE:  # describe los tensores que realmente se escriben
            value = ft_fields[field.name]
        elif field.name in ft_fields and ft_fields[field.name] != value and not isinstance(value, list):
            changed[field.name] = [ft_fields[field.name], value]
        writer.add_key_value(field.name, value, val_type, sub_type=sub_type)

    ft_by_name = {t.name: t for t in ft.tensors}
    tensors = [ft_by_name.get(t.name, t) for t in base.tensors]  # orden de la base; visión desde la base
    for t in tensors:
        writer.add_tensor_info(t.name, t.data.shape, t.data.dtype, t.data.nbytes, t.tensor_type)
    writer.write_header_to_file()
    writer.write_kv_data_to_file()
    writer.write_ti_data_to_file()
    for t in tensors:
        writer.write_tensor_data(t.data, tensor_endianess=ft.endianess)
    writer.close()
    return {'tensors': len(tensors), 'base_vision_tensors': len(missing), 'changed_keys': changed}


if __name__ == '__main__':
    import json
    print(json.dumps(adopt_base_metadata(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])),
                     ensure_ascii=False, indent=1))
