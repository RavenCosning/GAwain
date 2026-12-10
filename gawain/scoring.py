def urgency(part):
    return part.task_hours / max(part.days_left, 0.5)


def raw_score(part):
    return urgency(part) * part.grade_weight * part.units


def score_parts(parts):
    raw = [raw_score(p) for p in parts]
    top = max(raw)
    return [r / top for r in raw]


if __name__ == "__main__":
    import sys
    from gawain.loader import load_tasks
    from gawain.parts import split_all
    for path in sys.argv[1:]:
        parts = split_all(load_tasks(path))
        scores = score_parts(parts)
        print(f"\n{path}")
        ranked = sorted(zip(parts, scores), key=lambda x: -x[1])
        for p, s in ranked:
            print(f"  {s:.3f} | {p.name} | urgency {urgency(p):.2f}")