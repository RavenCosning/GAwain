import random
import statistics
import time
from gawain.ga import CONFIG
from gawain.loader import load_tasks
from gawain.parts import split_all
from gawain.scoring import score_parts
from gawain.exact import exhaustive
from gawain.planner import make_plan

SCENARIOS = {
    "normal": "data/normal.json",
    "exam_week": "data/exam_week.json",
    "overloaded": "data/overloaded.json",
}


def evaluate(path, cap=6, runs=10):
    tasks = load_tasks(path)
    parts = split_all(tasks)
    exact, exact_time = None, None
    if len(parts) <= 24:
        t = time.time()
        exact = exhaustive(parts, score_parts(parts), cap)[0]
        exact_time = time.time() - t
    fits, hours, times = [], [], []
    for seed in range(runs):
        t = time.time()
        plan = make_plan(tasks, cap, CONFIG, random.Random(seed))
        times.append(time.time() - t)
        fits.append(plan["fitness"])
        hours.append(plan["total_hours"])
    hit = None if exact is None else sum(abs(f - exact) < 1e-6 for f in fits)
    return {
        "parts": len(parts), "exact": exact, "best": max(fits),
        "mean": statistics.mean(fits), "std": statistics.pstdev(fits),
        "hit": hit, "runs": runs, "max_hours": max(hours), "cap": cap,
        "ga_time": statistics.mean(times), "exact_time": exact_time,
    }


def fmt(x, spec):
    return "n/a" if x is None else format(x, spec)


def to_markdown(results):
    lines = ["| Scenario | Parts | Exact best | GA best | GA mean | GA std | Runs matching exact | Max hours (cap) | GA time (s) | Exact time (s) |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for name, r in results.items():
        hit = "n/a" if r["hit"] is None else f"{r['hit']}/{r['runs']}"
        lines.append(f"| {name} | {r['parts']} | {fmt(r['exact'], '.4f')} | {r['best']:.4f} | "
                     f"{r['mean']:.4f} | {r['std']:.4f} | {hit} | {r['max_hours']:g} ({r['cap']:g}) | "
                     f"{r['ga_time']:.2f} | {fmt(r['exact_time'], '.1f')} |")
    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", type=float, default=6)
    ap.add_argument("--runs", type=int, default=10)
    a = ap.parse_args()
    results = {n: evaluate(p, a.cap, a.runs) for n, p in SCENARIOS.items()}
    table = to_markdown(results)
    print(table)
    with open("docs/results.md", "w", encoding="utf-8") as f:
        f.write(f"# Results ({a.runs} GA runs per scenario, cap {a.cap:g}h)\n\n{table}\n")