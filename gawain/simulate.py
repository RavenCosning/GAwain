import random
from dataclasses import replace
from gawain.ga import CONFIG
from gawain.planner import make_plan
from gawain.parts import split_all
from gawain.scoring import score_parts
from gawain.exact import exhaustive


def simulate(tasks, cap=6, days=7, config=CONFIG, seed=None, check_exact=True):
    """Plan each day, assume the plan is fully done, then update the tasks."""
    rng = random.Random(seed)
    current = list(tasks)
    log = []
    for day in range(1, days + 1):
        dropped = [t.name for t in current if t.hours > 1e-9 and t.days_left < 0]
        current = [t for t in current if t.hours > 1e-9 and t.days_left >= 0]
        if not current:
            break
        plan = make_plan(current, cap, config, rng)
        exact = None
        if check_exact:
            parts = split_all(current)
            if len(parts) <= 24:
                exact = exhaustive(parts, score_parts(parts), cap)[0]
        log.append({"day": day, "plan": plan, "exact": exact, "dropped": dropped,
                    "remaining": sum(t.hours for t in current)})
        done = {t.name: h for t, h in plan["items"]}
        current = [replace(t, hours=round(t.hours - done.get(t.name, 0), 6),
                           days_left=t.days_left - 1) for t in current]
    return log


if __name__ == "__main__":
    import argparse
    from gawain.loader import load_tasks
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--cap", type=float, default=6)
    ap.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    for d in simulate(load_tasks(a.path), a.cap, a.days):
        p = d["plan"]
        match = "" if d["exact"] is None else (
            f" | exact {d['exact']:.3f} {'OK' if abs(d['exact'] - p['fitness']) < 1e-6 else 'DIFFERENT'}")
        print(f"Day {d['day']}: {p['total_hours']:g}h/{p['cap']:g}h | fitness {p['fitness']:.3f}{match}"
              f" | remaining before plan {d['remaining']:g}h")
        for t, h in p["items"]:
            print(f"    {t.name}: {h:g}h")
        if d["dropped"]:
            print(f"    dropped (deadline passed): {', '.join(d['dropped'])}")