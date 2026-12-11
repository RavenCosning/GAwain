from gawain.scoring import score_parts


def fitness(chromosome, parts, scores, cap):
    chosen = [i for i, bit in enumerate(chromosome) if bit == 1]
    total_score = sum(scores[i] for i in chosen)
    total_hours = sum(parts[i].hours for i in chosen)
    over = max(0, total_hours - cap)
    return total_score - 2 * over


if __name__ == "__main__":
    import sys
    from gawain.loader import load_tasks
    from gawain.parts import split_all
    parts = split_all(load_tasks(sys.argv[1]))
    scores = score_parts(parts)
    cap = 6
    n = len(parts)
    none = [0] * n
    everything = [1] * n
    top3 = [1 if i in sorted(range(n), key=lambda i: -scores[i])[:3] else 0 for i in range(n)]
    for label, c in [("nothing", none), ("everything", everything), ("top 3 parts", top3)]:
        print(f"{label:12} fitness = {fitness(c, parts, scores, cap):.3f}")