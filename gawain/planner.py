from gawain.parts import split_all
from gawain.scoring import score_parts
from gawain.ga import run_ga, CONFIG


def make_plan(tasks, cap=6, config=CONFIG, rng=None):
    """Run the GA and merge the chosen parts back into hours per task."""
    parts = split_all(tasks)
    if not parts:
        return {"items": [], "total_hours": 0, "fitness": 0.0, "cap": cap}
    scores = score_parts(parts)
    best, fit, _ = run_ga(parts, scores, cap, config, rng)
    hours = {}
    for p, bit in zip(parts, best):
        if bit:
            name = p.name.rsplit(" (part", 1)[0]
            hours[name] = hours.get(name, 0) + p.hours
    by_name = {t.name: t for t in tasks}
    items = sorted(((by_name[n], h) for n, h in hours.items()),
                   key=lambda x: (x[0].days_left, x[0].name))
    return {"items": items, "total_hours": sum(hours.values()), "fitness": fit, "cap": cap}


def format_plan(plan):
    if not plan["items"]:
        return "Nothing to study today: no tasks with hours remaining."
    lines = [f"Plan for today ({plan['total_hours']:g}h of {plan['cap']:g}h cap):"]
    for t, h in plan["items"]:
        if t.days_left <= 0:
            due = "OVERDUE" if t.days_left < 0 else "due today"
        else:
            due = f"due in {t.days_left:g} day{'s' if t.days_left != 1 else ''}"
        lines.append(f"  - {t.name} ({t.subject}): {h:g}h, {due}")
    lines.append(f"Fitness: {plan['fitness']:.3f}")
    if plan["total_hours"] < plan["cap"]:
        lines.append("All of your remaining work fits within the cap.")
    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    from gawain.loader import load_tasks
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--cap", type=float, default=6)
    a = ap.parse_args()
    print(format_plan(make_plan(load_tasks(a.path), a.cap)))