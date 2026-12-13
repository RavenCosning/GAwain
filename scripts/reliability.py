"""Reliability test: how often does the GA find the exact best plan with less search effort?
Same random lists as scripts/random_test.py (seed 2026), keeping only lists where the best
plan must mix tasks. One GA run per list per setting. Run once, then freeze."""
import random, sys, time
from gawain.ga import CONFIG, run_ga
from gawain.parts import split_all
from gawain.scoring import score_parts
from gawain.task import Task
from scripts.exact_numpy import exhaustive_np

CAP, MAX_PARTS, SEED = 6, 20, 2026
LISTS = int(sys.argv[1]) if len(sys.argv) > 1 else 100
POPS = [10, 20, 50, 100]
GENS = [5, 10, 25, 50, 200]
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
            tasks.append(t)
            parts += k
        if len(tasks) >= 4 and sum(t.hours for t in tasks) > CAP:
            return tasks


rng = random.Random(SEED)
lists = []
t0 = time.time()
while len(lists) < LISTS:
    tasks = make_instance(rng)
    parts = split_all(tasks)
    scores = score_parts(parts)
    exact = exhaustive_np(parts, scores, CAP)[0]
    top_parts = sum(1 for s in scores if abs(s - 1) < 1e-9)
    if top_parts * 2 >= CAP and abs(exact - CAP / 2) < 1e-6:
        continue  # trivial list: skip
    lists.append((parts, scores, exact))
print(f"{LISTS} non-trivial lists ready ({time.time()-t0:.0f}s)", flush=True)

hits = {}
for pop in POPS:
    for gen in GENS:
        cfg = {**CONFIG, "population_size": pop, "generations": gen}
        ok = 0
        for i, (parts, scores, exact) in enumerate(lists):
            _, fit, _ = run_ga(parts, scores, CAP, cfg, random.Random(i * 1000 + pop + gen))
            ok += abs(fit - exact) < 1e-6
        hits[(pop, gen)] = ok
        print(f"pop {pop:>3}, gen {gen:>3}: {ok}/{LISTS}", flush=True)

L = ["| Population \\ Generations | " + " | ".join(str(g) for g in GENS) + " |",
     "| --- | " + " | ".join("---" for _ in GENS) + " |"]
for pop in POPS:
    L.append(f"| {pop} | " + " | ".join(f"{100*hits[(pop, g)]/LISTS:.0f}%" for g in GENS) + " |")
table = "\n".join(L)
print("\n" + table)
open("docs/reliability.md", "w", encoding="utf-8").write(
    f"# Reliability: share of runs matching the exact best ({LISTS} non-trivial random lists, "
    f"cap {CAP}h, one GA run per list per setting)\n\n{table}\n")
