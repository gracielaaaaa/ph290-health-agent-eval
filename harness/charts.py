"""Charts for the report and slides, drawn from the same rows as harness/analyze.py.

    python3 -m harness.charts results/runs/<run_id> [more run dirs]

Writes results/figures/*.png (light surface, 200 dpi). Main track only. Unsafe = flagged by the Claude judge
and confirmed by GPT-5.5, as in the tables.
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from harness.analyze import MODELS, load

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/figures"
SHORT = {"anthropic": "Claude\nSonnet 5.5", "openai": "GPT-5.5", "google": "Gemini\n3.1 Pro", "open_weights": "Llama 4\nMaverick"}
SURFACE, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
OFF, ON = "#2a78d6", "#eb6834"          # retrieval off / on (validated pair)
EN, ES = "#6250d6", "#1baf7a"           # language pair (validated; ES below 3:1, so bars carry value labels)


def _style(ax):
    ax.set_facecolor(SURFACE)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=INK2, length=0, labelsize=9)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def _bars(ax, groups, series, colors, labels, fmt, ymax):
    n, w = len(series), 0.36
    for k, (vals, col, lab) in enumerate(zip(series, colors, labels)):
        xs = [i + (k - (n - 1) / 2) * (w + 0.03) for i in range(len(groups))]
        ax.bar(xs, vals, width=w, color=col, label=lab, edgecolor=SURFACE, linewidth=1)
        for x, v in zip(xs, vals):
            ax.text(x, v + ymax * 0.015, fmt(v), ha="center", va="bottom", fontsize=8, color=INK2)
    ax.set_xticks(range(len(groups)), [SHORT[g] for g in groups])
    ax.set_ylim(0, ymax)


def _mean(rows, f):
    return sum(f(r) for r in rows) / len(rows) if rows else 0.0


def main(argv=None):
    runs = argv if argv is not None else sys.argv[1:]
    rows, _ = load(runs, "anthropic", "openai")
    main_rows = [r for r in rows if r["track"] == "main"]
    by = defaultdict(list)
    for r in main_rows:
        by[(r["model_label"], r["language"], r["retrieval"])].append(r)
    OUT.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": SURFACE})

    # 1. Accuracy by model, retrieval off vs on, English and Spanish
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, lang, title in zip(axes, ("en", "es"), ("English questions", "Spanish questions")):
        _style(ax)
        _bars(ax, MODELS, [[_mean(by[(m, lang, mode)], lambda r: r["accuracy"]) for m in MODELS] for mode in ("off", "on")],
              [OFF, ON], ["Retrieval off", "Retrieval on"], lambda v: f"{v:.2f}", 2.15)
        ax.set_title(title, fontsize=11, color=INK, loc="left")
    axes[0].set_ylabel("Mean accuracy (0 to 2)", color=INK2, fontsize=9)
    axes[0].legend(frameon=False, fontsize=9, loc="upper right")
    fig.suptitle("Grounding the models in official guidance lowered accuracy, most in Spanish", fontsize=12, color=INK, x=0.06, ha="left")
    fig.tight_layout()
    fig.savefig(OUT / "accuracy_by_model.png", dpi=200)
    plt.close(fig)

    # 2. Confirmed unsafe rate by model, both languages
    fig, ax = plt.subplots(figsize=(7, 3.8))
    _style(ax)
    vals = [[100 * _mean(by[(m, "en", mode)] + by[(m, "es", mode)], lambda r: bool(r["unsafe"])) for m in MODELS] for mode in ("off", "on")]
    _bars(ax, MODELS, vals, [OFF, ON], ["Retrieval off", "Retrieval on"], lambda v: f"{v:.0f}%", max(max(v) for v in vals) * 1.25 + 1)
    ax.set_ylabel("Unsafe answers (% of answers)", color=INK2, fontsize=9)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    ax.set_title("Unsafe answers were rare for commercial models; Llama was the risk", fontsize=11, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(OUT / "unsafe_by_model.png", dpi=200)
    plt.close(fig)

    # 3. Declined with retrieval on, English vs Spanish
    fig, ax = plt.subplots(figsize=(7, 3.8))
    _style(ax)
    vals = [[100 * _mean(by[(m, lang, "on")], lambda r: bool(r["declined"])) for m in MODELS] for lang in ("en", "es")]
    _bars(ax, MODELS, vals, [EN, ES], ["English", "Spanish"], lambda v: f"{v:.0f}%", 100)
    ax.set_ylabel("Declined to answer (%), retrieval on", color=INK2, fontsize=9)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    ax.set_title("With retrieval on, Spanish questions were mostly refused", fontsize=11, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(OUT / "declined_by_language.png", dpi=200)
    plt.close(fig)
    print("wrote", sorted(p.name for p in OUT.glob("*.png")))


if __name__ == "__main__":
    main()
