"""Fusiona el adapter LoRA con la base y crea el modelo afinado en Ollama como Q4_K_M, igual que la base.

Ollama no importa Mistral3ForConditionalGeneration desde safetensors ("unsupported MLX architecture"),
así que el camino es el de llama.cpp:
  1. fusionar el adapter con la base BF16 (safetensors);
  2. convert_hf_to_gguf.py -> GGUF f16;
  3. copiar los metadatos exactos del GGUF base de Ollama (tokenizador incluido; ver ft_data.gguf_meta);
  4. llama-quantize Q4_K_M (misma receta que produjo la base);
  5. Modelfile con el GGUF afinado + el proyector de visión de la base, y la misma TEMPLATE/PARSER;
  6. ollama create. Así la base y el afinado difieren solo en los pesos.

Uso (desde deliverable4/, en Colab):
  python train/export_ollama.py --adapter runs/train/adapter --out /content/export --llamacpp /content/llama.cpp
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

from ft_data.gguf_meta import adopt_base_metadata  # noqa: E402
from ft_data.train_utils import modelfile_for  # noqa: E402

# Sin tekken.json/params.json: con ellos AutoTokenizer devuelve MistralCommonBackend (sin .vocab) y el
# convertidor de llama.cpp falla. El vocabulario final viene igual del GGUF base (paso 3).
AUX_FILES = ['tokenizer.json', 'tokenizer_config.json', 'special_tokens_map.json',
             'chat_template.jinja', 'processor_config.json', 'generation_config.json']


def merge(base_model: str, adapter: Path, dest: Path) -> None:
    import torch
    from huggingface_hub import snapshot_download
    from peft import PeftModel
    from transformers import AutoModelForImageTextToText
    base = AutoModelForImageTextToText.from_pretrained(base_model, dtype=torch.bfloat16, low_cpu_mem_usage=True)
    merged = PeftModel.from_pretrained(base, str(adapter)).merge_and_unload()
    merged.save_pretrained(dest, safe_serialization=True)
    src = Path(snapshot_download(base_model, allow_patterns=AUX_FILES))
    for name in AUX_FILES:
        if (src / name).exists() and not (dest / name).exists():
            shutil.copy(src / name, dest / name)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def gguf_arch_and_types(path: Path) -> tuple[str, dict]:
    import gguf
    r = gguf.GGUFReader(str(path))
    arch = r.fields['general.architecture'].contents()
    return arch, dict(collections.Counter(t.tensor_type.name for t in r.tensors))


def base_blobs(modelfile: str) -> tuple[Path, Path | None]:
    """(GGUF de texto, proyector de visión) del Modelfile de la base en Ollama."""
    text, mmproj = None, None
    for p in re.findall(r'^FROM (.+)$', modelfile, flags=re.M):
        path = Path(p.strip())
        arch, _ = gguf_arch_and_types(path)
        if arch == 'clip':
            mmproj = path
        else:
            text = path
    if text is None:
        raise RuntimeError('el Modelfile base no tiene un GGUF de texto')
    return text, mmproj


def run(cmd: list[str], **kw) -> None:
    print('$', ' '.join(map(str, cmd)), flush=True)
    subprocess.run(cmd, check=True, **kw)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--adapter', type=Path, default=ROOT / 'runs' / 'train' / 'adapter')
    ap.add_argument('--config', type=Path, default=ROOT / 'train' / 'config.json')
    ap.add_argument('--out', type=Path, default=ROOT / 'runs' / 'export')
    ap.add_argument('--llamacpp', type=Path, required=True, help='checkout de llama.cpp con build/bin/llama-quantize')
    ap.add_argument('--skip-merge', action='store_true', help='usar <out>/merged ya existente')
    a = ap.parse_args(argv)
    cfg = json.loads(a.config.read_text(encoding='utf-8'))
    out = a.out.resolve()
    merged, gdir = out / 'merged', out / 'gguf'
    out.mkdir(parents=True, exist_ok=True)
    gdir.mkdir(exist_ok=True)
    if not a.skip_merge:
        merge(cfg['base_model'], a.adapter, merged)

    raw, qraw = out / 'ft-f16-raw.gguf', out / 'ft-q-raw.gguf'
    name = f"{cfg['ollama_model']}-{cfg['quantize']}.gguf"
    q = gdir / name
    run([sys.executable, str(a.llamacpp / 'convert_hf_to_gguf.py'), str(merged), '--outtype', 'f16',
         '--outfile', str(raw)])
    base_mf = subprocess.run(['ollama', 'show', '--modelfile', cfg['ollama_base']], capture_output=True,
                             text=True, check=True).stdout
    text_blob, mm_blob = base_blobs(base_mf)
    # Se cuantiza solo el modelo de lenguaje afinado; después se le ponen los metadatos de la base y, si el
    # GGUF base trae la torre de visión en el mismo archivo, sus tensores sin cambios (no se recuantizan).
    quantize = a.llamacpp / 'build' / 'bin' / 'llama-quantize'
    run([str(quantize), str(raw), str(qraw), cfg['quantize'].upper()])
    raw.unlink()
    meta_info = adopt_base_metadata(text_blob, qraw, q)
    qraw.unlink()

    _, base_types = gguf_arch_and_types(text_blob)
    _, ft_types = gguf_arch_and_types(q)
    files = [q]
    if mm_blob is not None:
        mm = gdir / 'mmproj-base.gguf'  # proyector de visión de la base, sin cambios
        shutil.copy(mm_blob, mm)
        files.append(mm)
    (gdir / 'Modelfile').write_text(modelfile_for(base_mf, [f'./{f.name}' for f in files]), encoding='utf-8')
    run(['ollama', 'create', cfg['ollama_model'], '-f', 'Modelfile'], cwd=gdir)

    commit = subprocess.run(['git', '-C', str(a.llamacpp), 'rev-parse', 'HEAD'], capture_output=True,
                            text=True).stdout.strip()
    info = {'ollama_model': cfg['ollama_model'], 'quantize': cfg['quantize'], 'llama_cpp_commit': commit,
            'metadata_from_base': str(text_blob.name), 'metadata_changed_from_converter': meta_info['changed_keys'],
            'base_vision_tensors': meta_info['base_vision_tensors'],
            'tensor_types': {'base': base_types, 'ft': ft_types},
            'gguf': [{'file': f.name, 'sha256': sha256(f), 'bytes': f.stat().st_size} for f in files]}
    if base_types != ft_types:
        print('AVISO: los tipos de tensor del afinado no coinciden con los de la base', base_types, ft_types)
    (out / 'export_meta.json').write_text(json.dumps(info, indent=1), encoding='utf-8')
    print(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
