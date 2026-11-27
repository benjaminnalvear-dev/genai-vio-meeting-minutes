"""Muestra para la revisión manual del equipo (Entregable 4).

Uso (desde deliverable4/, después de ft_data.build):
  python -m ft_data.review_sample --zip "../GenAI Constrained+Tool use/Fine Tuning.zip" \
      --synthetic data/synthetic/raw --rewrites data/train_fixes/statement_rewrites.json --out data/review
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import tempfile
from pathlib import Path

from minutes_agents.data import extract_dataset, load_split

from ft_data.build import load_synthetic
from ft_data.fix_train import fix_rubric

CSV_FIELDS = ['meeting_id', 'decision_id', 'statement_ok', 'state_ok', 'evidence_ok', 'notes']


def pick_sample(synthetic_ids: list[str], train_ids: list[str], *, n_syn: int = 20, n_train: int = 10,
                seed: int = 42) -> list[str]:
    rng = random.Random(seed)
    syn = sorted(rng.sample(sorted(synthetic_ids), min(n_syn, len(synthetic_ids))))
    trn = sorted(rng.sample(sorted(train_ids), min(n_train, len(train_ids))))
    return syn + trn


def render_sample(ids: list[str], data: dict[str, tuple[dict, dict]]) -> tuple[str, list[dict]]:
    lines = ['# Muestra para revisión manual', '',
             'Para cada decisión, marca en `checklist.csv` con 1 (correcto) o 0 (incorrecto): '
             '`statement_ok` (dice lo que se decidió), `state_ok` (estado y `supersedes` correctos) y '
             '`evidence_ok` (el turno citado respalda la decisión). Si falta una decisión, escríbelo en `notes`.', '']
    rows = []
    for mid in ids:
        tr, rub = data[mid]
        lines += [f"## {mid} · {tr.get('title', '')} ({tr.get('meeting_date', '')})", '', '### Transcripción', '']
        lines += [f"- `{u['id']}` {u['speaker']}: {u['text']}" for u in tr['utterances']]
        lines += ['', '### Decisiones gold', '', '| id | tema | enunciado | estado | condición | reemplaza a | evidencia |',
                  '|---|---|---|---|---|---|---|']
        for d in rub['decisions']:
            lines.append(f"| {d['id']} | {d['topic']} | {d['statement']} | {d['state']} | {d['condition'] or ''} "
                         f"| {d['supersedes'] or ''} | {d['evidence_id']} |")
            rows.append({'meeting_id': mid, 'decision_id': d['id'], 'statement_ok': '', 'state_ok': '',
                         'evidence_ok': '', 'notes': ''})
        lines.append('')
    return '\n'.join(lines), rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--zip', type=Path, required=True)
    ap.add_argument('--synthetic', type=Path, required=True)
    ap.add_argument('--rewrites', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args(argv)
    rewrites = json.loads(a.rewrites.read_text(encoding='utf-8'))
    with tempfile.TemporaryDirectory() as tmp:
        trs, gold = load_split(extract_dataset(a.zip, Path(tmp)), 'train')
    data = {m: (trs[m], fix_rubric(trs[m], gold[m], rewrites)) for m in trs}
    sy_trs, sy_rubs, _ = load_synthetic(a.synthetic)
    data.update({m: (sy_trs[m], sy_rubs[m]) for m in sy_trs})
    # Solo datos que entran al entrenamiento: las reuniones sintéticas (train se excluye, ver build.py).
    ids = pick_sample(list(sy_trs), [], n_syn=25, n_train=0)
    md, rows = render_sample(ids, data)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / 'sample.md').write_text(md, encoding='utf-8')
    with open(a.out / 'checklist.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f'{len(ids)} reuniones, {len(rows)} decisiones -> {a.out}')


if __name__ == '__main__':
    main()
