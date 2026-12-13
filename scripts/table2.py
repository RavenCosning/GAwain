"""Table II: GA vs exact on the three scenarios (10 GA runs each, cap 6h). Run once, then freeze."""
import random, statistics, time
from gawain.ga import CONFIG
from gawain.loader import load_tasks
from gawain.parts import split_all
from gawain.scoring import score_parts
from gawain.planner import make_plan
from scripts.exact_numpy import exhaustive_np

CAP, RUNS = 6, 10
rows = []
for name in ["normal", "exam_week", "overloaded"]:
    tasks = load_tasks(f"data/{name}.json")
    parts = split_all(tasks)
    t = time.time()
    exact = exhaustive_np(parts, score_parts(parts), CAP)[0]
    exact_t = time.time() - t
    fits, times = [], []
    for seed in range(RUNS):
        t = time.time()
        plan = make_plan(tasks, CAP, CONFIG, random.Random(seed))
        times.append(time.time() - t)
        fits.append(plan["fitness"])
    hit = sum(abs(f - exact) < 1e-6 for f in fits)
    rows.append((name, len(parts), exact, max(fits), statistics.mean(fits), hit, statistics.mean(times), exact_t))

L = ["| Scenario | Parts | Exact best | GA best | GA mean | Runs matching exact | GA time (s) | Exact time (s) |",
     "| --- | --- | --- | --- | --- | --- | --- | --- |"]
for n, p, ex, b, m, h, gt, et in rows:
    L.append(f"| {n.replace('_',' ')} | {p} | {ex:.4f} | {b:.4f} | {m:.4f} | {h}/{RUNS} | {gt:.2f} | {et:.1f} |")
table = "\n".join(L)
print(table)
open("docs/table2.md", "w", encoding="utf-8").write(f"# Table II: GA vs exact (cap {CAP}h, {RUNS} GA runs)\n\n{table}\n")
