"""Curvas de loss (train por paso, eval por punto de evaluación) desde log_history.json.

Uso: python train/plot_loss.py --log runs/train/log_history.json --out runs/train/loss_curves.png
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def curves(log: list[dict]) -> tuple[list, list]:
    train = [(e['step'], e['loss']) for e in log if 'loss' in e and 'step' in e]
    evals = [(e['step'], e['eval_loss']) for e in log if 'eval_loss' in e]
    return train, evals


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args(argv)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    train, evals = curves(json.loads(a.log.read_text(encoding='utf-8')))
    fig, ax = plt.subplots(figsize=(4.2, 2.4), dpi=200)
    ax.plot(*zip(*train), color='#2a6fdb', lw=1.2, label='train')
    if evals:
        ax.plot(*zip(*evals), color='#d9480f', lw=1.6, marker='o', ms=3, label='eval (held-out synthetic)')
    ax.set_xlabel('optimizer step')
    ax.set_ylabel('loss')
    ax.grid(alpha=.3)
    ax.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    a.out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.out)
    fig.savefig(a.out.with_suffix('.pdf'))
    print(a.out)


if __name__ == '__main__':
    main()
