"""Reproduce the seed-0 convergence runs for the GAwain paper.

Run from the repository root: python -m scripts.plot_convergence
Writes paper/fig1_convergence.png, leaving docs/fig1_convergence.png and
all recorded experimental result files unchanged.
"""
import random
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator, ScalarFormatter

from gawain.ga import CONFIG, run_ga
from gawain.loader import load_tasks
from gawain.parts import split_all
from gawain.scoring import score_parts

CAP, SEED = 6, 0
SCENARIOS = [
    ("normal", "Normal", "#244B83", "-", "o", 3, 3.1250),
    ("exam_week", "Exam week", "#277B78", "--", "s", 11, 2.9921),
    ("overloaded", "Overloaded", "#A65D28", ":", "^", 17, 3.1310),
]


def main():
    histories = []
    for name, label, color, style, marker, expected_gen, expected_fit in SCENARIOS:
        parts = split_all(load_tasks(f"data/{name}.json"))
        _, fit, hist = run_ga(parts, score_parts(parts), CAP, CONFIG,
                              random.Random(SEED))
        first = next(i for i, v in enumerate(hist)
                     if abs(v - hist[-1]) < 1e-9) + 1
        if (len(hist) != 200 or first != expected_gen or
                round(fit, 4) != expected_fit or
                any(a > b for a, b in zip(hist, hist[1:]))):
            raise RuntimeError(f"{name}: convergence differs from recorded results")
        print(f"{name}: initial {hist[0]:.8f}, final {fit:.8f}, "
              f"first at generation {first}, {len(hist)} generations")
        histories.append((label, color, style, marker, first, hist))

    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
        "font.size": 8.5,
        "axes.labelsize": 9,
        "axes.linewidth": 0.65,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "xtick.major.size": 2.8,
        "ytick.major.size": 2.8,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "savefig.facecolor": "white",
    })
    fig, ax = plt.subplots(figsize=(3.45, 2.45), dpi=600)
    for label, color, style, marker, first, hist in histories:
        # Each step starts at the generation at which its fitness was observed.
        x = range(1, len(hist) + 1)
        ax.step(x, hist, where="post", color=color, linestyle=style,
                linewidth=1.25, marker=marker, markevery=[first - 1],
                markersize=3.7, markerfacecolor="white", markeredgewidth=0.9,
                label=label)
    ax.set_xscale("log")
    ax.set_xlim(0.95, 215)
    ax.set_ylim(-13, 3.9)
    ax.xaxis.set_major_locator(FixedLocator([1, 2, 5, 10, 20, 50, 100, 200]))
    ax.xaxis.set_major_formatter(ScalarFormatter())
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_yticks([-12, -9, -6, -3, 0, 3])
    ax.set_xlabel("Generation (log scale)", labelpad=3)
    ax.set_ylabel("Best fitness so far", labelpad=3)
    ax.grid(axis="y", color="#E4E6E9", linewidth=0.4)
    ax.set_axisbelow(True)
    ax.legend(loc="lower right", fontsize=8.5, frameon=True,
              facecolor="white", edgecolor="none", framealpha=1,
              handlelength=2.4, labelspacing=0.40, borderaxespad=0.70)
    fig.tight_layout(pad=0.65)
    output = Path("paper/fig1_convergence.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=600)
    plt.close(fig)
    print(f"Saved {output}; original docs figure preserved.")


if __name__ == "__main__":
    main()
