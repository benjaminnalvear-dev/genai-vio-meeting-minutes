"""Fusiona el adapter LoRA con la base, crea el modelo afinado en Ollama (q4_K_M) y copia sus GGUF.

Uso (desde deliverable4/, en Colab después de entrenar):
  python train/export_ollama.py --adapter runs/train/adapter --out runs/export
El modelo queda en Ollama como config['ollama_model'] (ministral-3-decisions-ft), que es el que
usa la condición `ft` del grafo. Los GGUF copiados en <out>/gguf son exactamente los que sirve Ollama.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

from ft_data.train_utils import modelfile_for  # noqa: E402

AUX_FILES = ['tokenizer.json', 'tokenizer_config.json', 'special_tokens_map.json', 'tekken.json',
             'chat_template.jinja', 'processor_config.json', 'generation_config.json', 'params.json']


def merge(base_model: str, adapter: Path, dest: Path) -> None:
    import torch
    from huggingface_hub import snapshot_download
    from peft import PeftModel
    from transformers import AutoModelForImageTextToText
    base = AutoModelForImageTextToText.from_pretrained(base_model, dtype=torch.float16, low_cpu_mem_usage=True)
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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--adapter', type=Path, default=ROOT / 'runs' / 'train' / 'adapter')
    ap.add_argument('--config', type=Path, default=ROOT / 'train' / 'config.json')
    ap.add_argument('--out', type=Path, default=ROOT / 'runs' / 'export')
    ap.add_argument('--skip-merge', action='store_true', help='usar <out>/merged ya existente')
    a = ap.parse_args(argv)
    cfg = json.loads(a.config.read_text(encoding='utf-8'))
    out = a.out.resolve()
    merged = out / 'merged'
    out.mkdir(parents=True, exist_ok=True)
    if not a.skip_merge:
        merge(cfg['base_model'], a.adapter, merged)

    base_mf = subprocess.run(['ollama', 'show', '--modelfile', cfg['ollama_base']], capture_output=True,
                             text=True, check=True).stdout
    (out / 'Modelfile').write_text(modelfile_for(base_mf, './merged'), encoding='utf-8')
    subprocess.run(['ollama', 'create', cfg['ollama_model'], '-q', cfg['quantize'], '-f', 'Modelfile'],
                   cwd=out, check=True)

    ft_mf = subprocess.run(['ollama', 'show', '--modelfile', cfg['ollama_model']], capture_output=True,
                           text=True, check=True).stdout
    blobs = [Path(p.strip()) for p in re.findall(r'^FROM (.+)$', ft_mf, flags=re.M)]
    gdir = out / 'gguf'
    gdir.mkdir(exist_ok=True)
    files = []
    for k, blob in enumerate(blobs):
        name = f"{cfg['ollama_model']}-{cfg['quantize']}" + ('' if k == 0 else f'-part{k}') + '.gguf'
        shutil.copy(blob, gdir / name)
        files.append({'file': name, 'sha256': sha256(gdir / name), 'bytes': (gdir / name).stat().st_size})
    # Modelfile publicable: apunta a los GGUF copiados (mismo TEMPLATE/PARSER que la base).
    pub = modelfile_for(base_mf, f"./{files[0]['file']}")
    for f in files[1:]:
        pub = pub.replace(f"FROM ./{files[0]['file']}", f"FROM ./{files[0]['file']}\nFROM ./{f['file']}", 1)
    (gdir / 'Modelfile').write_text(pub, encoding='utf-8')
    info = {'ollama_model': cfg['ollama_model'], 'quantize': cfg['quantize'], 'gguf': files}
    (out / 'export_meta.json').write_text(json.dumps(info, indent=1), encoding='utf-8')
    print(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
