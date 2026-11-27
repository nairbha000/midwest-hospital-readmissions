"""Build the README charts from the SQL outputs."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).parent
OUT, CH = ROOT / "outputs", ROOT / "charts"
BLUE, GRAY, TEXT, SUB = "#257de0", "#b8b8b8", "#191919", "#666666"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": "#cccccc", "axes.labelcolor": SUB,
                     "xtick.color": SUB, "ytick.color": SUB, "axes.spines.top": False,
                     "axes.spines.right": False})


def bar_labels(ax, bars, fmt):
    for b in bars:
        ax.annotate(fmt(b.get_height()), (b.get_x() + b.get_width() / 2, b.get_height()),
                    ha="center", va="bottom", fontsize=10, color=TEXT, xytext=(0, 3), textcoords="offset points")


def main() -> None:
    CH.mkdir(exist_ok=True)
    s = pd.read_csv(OUT / "03_state_summary.csv")
    fig, ax = plt.subplots(figsize=(6, 3.6))
    colors = [BLUE if st == "IL" else GRAY for st in s.state]
    bars = ax.bar(s.state, s.pct_measures_above_1, color=colors, width=0.55)
    bar_labels(ax, bars, lambda v: f"{v:.0f}%")
    ax.set_ylabel("% of scored measures above expected")
    ax.set_title("Illinois readmits above expected far more often", loc="left", color=TEXT, fontsize=12)
    ax.set_ylim(0, 70); ax.yaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
    fig.tight_layout(); fig.savefig(CH / "state_comparison.png", dpi=160); plt.close(fig)

    c = pd.read_csv(OUT / "04_condition_breakdown.csv").sort_values("est_excess_readmissions")
    names = {"HF": "Heart failure", "PN": "Pneumonia", "AMI": "Heart attack", "COPD": "COPD",
             "HIP-KNEE": "Hip/knee replacement", "CABG": "Bypass surgery"}
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    colors = [BLUE if x in ("HF", "PN") else GRAY for x in c.condition]
    bars = ax.barh([names[x] for x in c.condition], c.est_excess_readmissions, color=colors, height=0.55)
    for b in bars:
        ax.annotate(f"{b.get_width():.0f}", (b.get_width(), b.get_y() + b.get_height() / 2),
                    va="center", fontsize=10, color=TEXT, xytext=(4, 0), textcoords="offset points")
    ax.set_xlabel("Estimated readmissions above expected (3-yr period)")
    ax.set_title("Heart failure and pneumonia lead", loc="left", color=TEXT, fontsize=12)
    ax.xaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
    fig.tight_layout(); fig.savefig(CH / "conditions.png", dpi=160); plt.close(fig)

    r = pd.read_csv(OUT / "06_rating_vs_readmissions.csv")
    r = r[r.star_rating.astype(str) != "Not rated"]
    fig, ax = plt.subplots(figsize=(6, 3.6))
    vals = r.avg_weighted_err.values
    labels = [f"{x}★" for x in r.star_rating]
    bars = ax.bar(labels, vals - 1.0, bottom=1.0, color=[BLUE if v > 1 else GRAY for v in vals], width=0.55)
    for b, v in zip(bars, vals):
        y = 1.0 + (v - 1.0)
        ax.annotate(f"{v:.3f}", (b.get_x() + b.get_width() / 2, y), ha="center",
                    va="bottom" if v > 1 else "top", fontsize=10, color=TEXT,
                    xytext=(0, 3 if v > 1 else -3), textcoords="offset points")
    ax.axhline(1.0, color=SUB, linewidth=1)
    ax.annotate("1.0 = expected", (4.35, 1.0), va="bottom", ha="right", fontsize=9, color=SUB, xytext=(0, 2), textcoords="offset points")
    ax.set_ylim(0.95, 1.07); ax.set_ylabel("Avg excess readmission ratio")
    ax.set_title("Lower star ratings, higher readmissions", loc="left", color=TEXT, fontsize=12)
    ax.yaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
    fig.tight_layout(); fig.savefig(CH / "rating_vs_readmissions.png", dpi=160); plt.close(fig)


if __name__ == "__main__":
    main()
