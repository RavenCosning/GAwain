"""Random-instance test: GA vs exact on random task lists (cap 6h). Run once, then freeze."""
import random, statistics, time
from gawain.ga import CONFIG, run_ga
from gawain.parts import split_all
from gawain.scoring import score_parts
from gawain.task import Task
from scripts.exact_numpy import exhaustive_np

CAP, N, MAX_PARTS, SEED = 6, 200, 20, 2026
HOURS = [1, 2, 3, 4, 5, 6, 8, 10]
DAYS = [0, 0.5, 1, 2, 3, 4, 5, 6, 7]
WEIGHTS = [5, 10, 15, 20, 25, 30, 50, 70]
UNITS = [3, 3, 3, 4]

def make_instance(rng):
    while True:
        tasks, parts = [], 0
        while len(tasks) < 8:
            t = Task(f"T{len(tasks)+1}", "X", rng.choice(HOURS), rng.choice(DAYS),
                     rng.choice(WEIGHTS), rng.choice(UNITS))
            k = len(split_all([t]))
            if parts + k > MAX_PARTS:
                break
            tasks.append(t); parts += k
        if len(tasks) >= 4 and sum(t.hours for t in tasks) > CAP:
            return tasks

rng = random.Random(SEED)
rows = []
t0 = time.time()
for i in range(N):
    tasks = make_instance(rng)
    parts = split_all(tasks); scores = score_parts(parts)
    exact = exhaustive_np(parts, scores, CAP)[0]
    _, fit, _ = run_ga(parts, scores, CAP, CONFIG, random.Random(i))
    # trivial = the best plan is just the top-scoring parts (3 parts of score 1.0 fill the cap)
    top_parts = sum(1 for s in scores if abs(s - 1) < 1e-9)
    trivial = top_parts * 2 >= CAP and abs(exact - CAP / 2) < 1e-6
    rows.append((len(parts), exact, fit, trivial))

gaps = [e - f for _, e, f, _ in rows]
match = sum(abs(g) < 1e-6 for g in gaps)
nt = [r for r in rows if not r[3]]
nt_match = sum(abs(e - f) < 1e-6 for _, e, f, _ in nt)
worst = max(gaps)
rel = [g / e for g, (_, e, _, _) in zip(gaps, rows) if e > 0]
L = ["| Measure | Value |", "| --- | --- |",
     f"| Random task lists | {N} |",
     f"| Parts per list (min / mean / max) | {min(r[0] for r in rows)} / {statistics.mean(r[0] for r in rows):.1f} / {max(r[0] for r in rows)} |",
     f"| GA matched exact best | {match}/{N} |",
     f"| Lists where best plan is not just the top-scoring parts | {len(nt)} |",
     f"| GA matched exact on those | {nt_match}/{len(nt)} |",
     f"| Worst gap (exact - GA) | {worst:.4f} |",
     f"| Worst relative gap | {max(rel):.4%} |"]
table = "\n".join(L)
print(table, f"\n({time.time()-t0:.0f}s)")
open("docs/random_test.md", "w", encoding="utf-8").write(
    f"# Random test: GA vs exact ({N} lists, cap {CAP}h, 1 GA run per list, seed {SEED})\n\n{table}\n")
