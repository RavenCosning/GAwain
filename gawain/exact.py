from gawain.fitness import fitness


def exhaustive(parts, scores, cap):
    """Try every plan (Gray code, one flip per step). Practical up to ~24 parts."""
    n = len(parts)
    if n > 24:
        raise ValueError(f"{n} parts is too many for exhaustive search (max 24)")
    hours = [p.hours for p in parts]
    on = [False] * n
    mask = best_mask = 0
    total_s = total_h = 0.0
    best = 0.0  # the empty plan
    for k in range(1, 2 ** n):
        i = (k & -k).bit_length() - 1
        if on[i]:
            on[i] = False
            total_s -= scores[i]
            total_h -= hours[i]
        else:
            on[i] = True
            total_s += scores[i]
            total_h += hours[i]
        mask ^= 1 << i
        f = total_s - 2 * max(0.0, total_h - cap)
        if f > best:
            best, best_mask = f, mask
    chromosome = [(best_mask >> i) & 1 for i in range(n)]
    return fitness(chromosome, parts, scores, cap), chromosome


if __name__ == "__main__":
    import sys
    import time
    from gawain.loader import load_tasks
    from gawain.parts import split_all
    from gawain.scoring import score_parts
    for path in sys.argv[1:]:
        parts = split_all(load_tasks(path))
        scores = score_parts(parts)
        t = time.time()
        best, c = exhaustive(parts, scores, 6)
        hrs = sum(p.hours for p, b in zip(parts, c) if b)
        print(f"\n{path}: {len(parts)} parts, best fitness {best:.4f}, {hrs}h, {time.time() - t:.1f}s")
        for p, b in zip(parts, c):
            if b:
                print(f"  {p.name} | {p.hours}h")