"""Table II: GA vs exact on the three scenarios (cap 6h, 10 GA runs, 3 exact runs).
Times cover the solver only (parts and scores are prepared beforehand) and use perf_counter.
Fitness values are checked against the frozen results. Run once on the author's PC, then freeze."""
import platform, random, statistics, sys, time
from gawain.ga import CONFIG, run_ga
from gawain.loader import load_tasks
from gawain.parts import split_all
from gawain.scoring import score_parts
from scripts.exact_numpy import exhaustive_np

CAP, RUNS, EXACT_RUNS = 6, 10, 3
FROZEN = {"normal": 3.1250, "exam_week": 2.9921, "overloaded": 3.1310}  # exact best, 4 decimals


def fmt_ms(ms):
    return f"{ms:.1f}" if ms < 10 else f"{ms:.0f}"


rows = []
for name in ["normal", "exam_week", "overloaded"]:
    parts = split_all(load_tasks(f"data/{name}.json"))
    scores = score_parts(parts)

    exhaustive_np(parts, scores, CAP)                      # warm-up, not timed
    exact_times = []
    for _ in range(EXACT_RUNS):
        t = time.perf_counter()
        exact = exhaustive_np(parts, scores, CAP)[0]
        exact_times.append((time.perf_counter() - t) * 1000)

    fits, ga_times = [], []
    for seed in range(RUNS):
        t = time.perf_counter()
        fit = run_ga(parts, scores, CAP, CONFIG, random.Random(seed))[1]
        ga_times.append((time.perf_counter() - t) * 1000)
        fits.append(fit)

    if round(exact, 4) != FROZEN[name]:
        sys.exit(f"STOP: exact best for {name} is {exact:.4f}, frozen value is {FROZEN[name]:.4f}. Do not commit.")
    hit = sum(abs(f - exact) < 1e-6 for f in fits)
    rows.append((name, len(parts), exact, max(fits), statistics.mean(fits), hit,
                 statistics.mean(ga_times), statistics.mean(exact_times)))

L = ["| Scenario | Parts | Exact best | GA best | GA mean | Runs matching exact | GA time (ms) | Exact time (ms) |",
     "| --- | --- | --- | --- | --- | --- | --- | --- |"]
for n, p, ex, b, m, h, gt, et in rows:
    L.append(f"| {n.replace('_', ' ')} | {p} | {ex:.4f} | {b:.4f} | {m:.4f} | {h}/{RUNS} | {fmt_ms(gt)} | {fmt_ms(et)} |")
table = "\n".join(L)
print(table)
env = f"Python {platform.python_version()}, {platform.processor()}"
print(env)
open("docs/table2.md", "w", encoding="utf-8").write(
    f"# Table II: GA vs exact (cap {CAP}h, {RUNS} GA runs, {EXACT_RUNS} exact runs; solver time only, mean)\n\n{table}\n\n{env}\n")