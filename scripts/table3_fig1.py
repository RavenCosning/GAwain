"""Table III (effect of daily cap on exam week) and Fig. 1 (convergence). Run once, then freeze."""
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from gawain.ga import CONFIG, run_ga
from gawain.loader import load_tasks
from gawain.parts import split_all
from gawain.scoring import score_parts
from gawain.exact import exhaustive

RUNS = 10
CAPS = [4, 6, 8, 10]

# ---- Table III: exam week at different daily caps
parts = split_all(load_tasks("data/exam_week.json"))
scores = score_parts(parts)
rows = []
for cap in CAPS:
    ex_fit, ex_c = exhaustive(parts, scores, cap)
    ex_hours = sum(p.hours for p, b in zip(parts, ex_c) if b)
    fits = []
    for seed in range(RUNS):
        best, fit, _ = run_ga(parts, scores, cap, CONFIG, random.Random(seed))
        fits.append(fit)
    hit = sum(abs(f - ex_fit) < 1e-6 for f in fits)
    rows.append((cap, ex_hours, ex_fit, max(fits), hit))

lines = ["| Daily cap (h) | Hours planned | Exact best | GA best | Runs matching exact |",
         "| --- | --- | --- | --- | --- |"]
for cap, h, ex, ga, hit in rows:
    lines.append(f"| {cap} | {h:g} | {ex:.4f} | {ga:.4f} | {hit}/{RUNS} |")
table = "\n".join(lines)
print(table)
with open("docs/table3.md", "w", encoding="utf-8") as f:
    f.write(f"# Table III: effect of daily cap on exam_week ({RUNS} GA runs per cap)\n\n{table}\n")

# ---- Fig. 1: convergence of one GA run (seed 0), cap 6h, all three scenarios
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman", "Liberation Serif", "DejaVu Serif"]
fig, ax = plt.subplots(figsize=(3.4, 2.4), dpi=300)
for name, style in [("normal", "-"), ("exam_week", "--"), ("overloaded", ":")]:
    p = split_all(load_tasks(f"data/{name}.json"))
    s = score_parts(p)
    _, _, hist = run_ga(p, s, 6, CONFIG, random.Random(0))
    first = next(i for i, v in enumerate(hist) if abs(v - hist[-1]) < 1e-9) + 1
    print(f"{name}: final {hist[-1]:.4f}, reached at generation {first}")
    ax.plot(range(1, len(hist) + 1), hist, style, color="black", linewidth=1.2, label=name.replace("_", " "))
ax.set_xlabel("Generation", fontsize=8)
ax.set_ylabel("Best fitness so far", fontsize=8)
ax.tick_params(labelsize=8)
ax.set_xscale("log")
ax.legend(fontsize=8, frameon=False)
fig.tight_layout()
fig.savefig("docs/fig1_convergence.png")
