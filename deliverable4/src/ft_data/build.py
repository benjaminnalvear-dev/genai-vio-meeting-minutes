"""Dataset de trayectorias ReAct del Agente de Decisiones (Entregable 4).

Cada ejemplo reproduce lo que el agente ve en el sistema del D3 (condición `ft`):
  system (decisions.v3, sin few-shot) → user (transcripción, formato D2)
  → assistant paso 1: call_tools [find_revision_cues]
  → user: OBSERVACIONES (salida real de la herramienta)
  → assistant paso 2: finish con topic_plan + decisiones gold.

Uso (desde deliverable4/):
  python -m ft_data.build --zip "../GenAI Constrained+Tool use/Fine Tuning.zip" \
      --synthetic data/synthetic/raw --rewrites data/train_fixes/statement_rewrites.json --out data/build
"""
from __future__ import annotations

import argparse
import json
import random
import tempfile
from collections import Counter
from pathlib import Path
from typing import Callable

from minutes_agents.agents.base import user_message
from minutes_agents.data import extract_dataset, load_split
from minutes_agents.prompts import load_prompt
from minutes_agents.tools import find_revision_cues

from ft_data.fix_train import fix_rubric
from ft_data.separation import overlapping_ids, separation_report
from ft_data.validate import validate_meeting

DECISION_KEYS = ['id', 'topic', 'statement', 'state', 'condition', 'supersedes', 'evidence_id']
SYSTEM_PROMPT = 'decisions.v3'
THOUGHT_STEP1 = ('Primero pido las señales de reemplazo, rechazo, aprobación o pendiente para '
                 'seguir cada tema hasta su último turno.')


def _dump(obj) -> str:
    return json.dumps(obj, ensure_ascii=False)


def _thought_step2(rub: dict) -> str:
    parts = []
    for p in rub['topic_plan']:
        states = [d['state'] for d in rub['decisions'] if d['topic'] == p['topic']]
        parts.append(f"{p['topic']} ({' → '.join(states)})")
    return f"Encontré {len(parts)} temas: " + '; '.join(parts) + '.'


def trajectory(tr: dict, rub: dict, system_text: str) -> list[dict]:
    step1 = {'thought': THOUGHT_STEP1, 'action': 'call_tools',
             'tool_calls': [{'tool': 'find_revision_cues', 'evidence_id': None, 'name': None}],
             'topic_plan': [], 'decisions': []}
    step2 = {'thought': _thought_step2(rub), 'action': 'finish', 'tool_calls': [],
             'topic_plan': [{'topic': p['topic'], 'evidence_ids': list(p['evidence_ids'])}
                            for p in rub['topic_plan']],
             'decisions': [{k: d[k] for k in DECISION_KEYS} for d in rub['decisions']]}
    return [{'role': 'system', 'content': system_text},
            {'role': 'user', 'content': user_message(tr)},
            {'role': 'assistant', 'content': _dump(step1)},
            {'role': 'user', 'content': 'OBSERVACIONES:\n' + _dump([find_revision_cues(tr)])},
            {'role': 'assistant', 'content': _dump(step2)}]


def filter_by_length(examples: list[dict], count: Callable[[dict], int], max_len: int):
    """Descarta (nunca trunca) los ejemplos más largos que max_len tokens."""
    kept, dropped = [], []
    for e in examples:
        (kept if count(e) <= max_len else dropped).append(e)
    return kept, [e['id'] for e in dropped]


def dedupe_transcripts(trs: dict) -> list[str]:
    """IDs en orden, sin reuniones cuyo texto repite el de una anterior (train trae 20 escenarios
    repetidos: TR01 = TR21 = TR41)."""
    seen, keep = set(), []
    for mid in sorted(trs):
        key = tuple(u['text'] for u in trs[mid]['utterances'])
        if key not in seen:
            seen.add(key)
            keep.append(mid)
    return keep


def load_synthetic(folder: Path) -> tuple[dict, dict, dict]:
    trs, rubs, invalid = {}, {}, {}
    for tp in sorted(Path(folder).glob('*_transcript.json')):
        rp = tp.with_name(tp.name.replace('_transcript', '_rubric'))
        try:
            tr = json.loads(tp.read_text(encoding='utf-8'))
            rub = json.loads(rp.read_text(encoding='utf-8'))
        except (OSError, ValueError) as exc:
            invalid[tp.stem.split('_')[0]] = [repr(exc)]
            continue
        errs = validate_meeting(tr, rub)
        if errs:
            invalid[tr.get('meeting_id', tp.stem)] = errs
            continue
        trs[tr['meeting_id']], rubs[tr['meeting_id']] = tr, rub
    return trs, rubs, invalid


def _stats(rows: list[dict], rubs: dict) -> dict:
    states = Counter(d['state'] for r in rows for d in rubs[r['id']]['decisions'])
    words = [len(d['statement'].split()) for r in rows for d in rubs[r['id']]['decisions']]
    cond = sum(d['condition'] is not None for r in rows for d in rubs[r['id']]['decisions'])
    return {'meetings': len(rows), 'by_source': dict(Counter(r['source'] for r in rows)),
            'decisions': sum(states.values()), 'by_state': dict(states), 'conditional': cond,
            'mean_statement_words': round(sum(words) / len(words), 1) if words else 0}


def build(zip_path: Path, synthetic: Path, rewrites_path: Path, out: Path,
          eval_frac: float = 0.1, seed: int = 42) -> dict:
    system_text = load_prompt(SYSTEM_PROMPT).text
    rewrites = json.loads(Path(rewrites_path).read_text(encoding='utf-8'))
    with tempfile.TemporaryDirectory() as tmp:
        root = extract_dataset(zip_path, Path(tmp))
        tr_train, gold_train = load_split(root, 'train')
        tr_val, _ = load_split(root, 'validation')
        tr_test, _ = load_split(root, 'test')
    rubs = {mid: fix_rubric(tr_train[mid], gold_train[mid], rewrites) for mid in tr_train}
    trs = dict(tr_train)
    sy_trs, sy_rubs, invalid = load_synthetic(synthetic)
    trs.update(sy_trs)
    rubs.update(sy_rubs)
    sy_ids = sorted(sy_trs)
    eval_ids = set(random.Random(seed).sample(sy_ids, max(1, round(eval_frac * len(sy_ids))))) if sy_ids else set()

    def row(mid, source):
        return {'id': mid, 'source': source, 'messages': trajectory(trs[mid], rubs[mid], system_text)}
    unique_ids = dedupe_transcripts(tr_train)
    # Train y validation comparten escenarios de plantilla (TR01 = VA01): esos no se entrenan.
    in_val = set(overlapping_ids({m: tr_train[m] for m in unique_ids}, tr_val))
    train_ids = [m for m in unique_ids if m not in in_val]
    train_rows = [row(m, 'train') for m in train_ids] + \
                 [row(m, 'synthetic') for m in sy_ids if m not in eval_ids]
    eval_rows = [row(m, 'synthetic') for m in sorted(eval_ids)]

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in (('train', train_rows), ('eval', eval_rows)):
        with open(out / f'{name}.jsonl', 'w', encoding='utf-8', newline='\n') as f:
            for r in rows:
                f.write(_dump(r) + '\n')
    stats = {'system_prompt': SYSTEM_PROMPT, 'seed': seed, 'eval_frac': eval_frac,
             'train': _stats(train_rows, rubs), 'eval': _stats(eval_rows, rubs),
             'eval_ids': sorted(eval_ids), 'synthetic_invalid': invalid,
             'statement_rewrites': len(rewrites),
             'train_duplicates_dropped': sorted(set(tr_train) - set(unique_ids)),
             'train_dropped_overlap_validation': sorted(in_val)}
    used = {r['id']: trs[r['id']] for r in train_rows + eval_rows}
    sep = {'vs_test': separation_report(used, tr_test), 'vs_validation': separation_report(used, tr_val)}
    (out / 'stats.json').write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding='utf-8')
    (out / 'separation.json').write_text(json.dumps(sep, ensure_ascii=False, indent=1), encoding='utf-8')
    return {'stats': stats, 'separation': sep}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--zip', type=Path, required=True)
    ap.add_argument('--synthetic', type=Path, required=True)
    ap.add_argument('--rewrites', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--eval-frac', type=float, default=0.1)
    ap.add_argument('--seed', type=int, default=42)
    a = ap.parse_args(argv)
    res = build(a.zip, a.synthetic, a.rewrites, a.out, a.eval_frac, a.seed)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
