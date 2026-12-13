"""Exhaustive search over all 2^n plans, vectorised with numpy (same fitness as gawain/exact.py)."""
import sys, time
import numpy as np
from gawain.loader import load_tasks
from gawain.parts import split_all
from gawain.scoring import score_parts


def exhaustive_np(parts, scores, cap, low_bits=20):
    n = len(parts)
    s = np.array(scores, dtype=np.float64)
    h = np.array([p.hours for p in parts], dtype=np.float64)
    lo = min(n, low_bits)
    hi = n - lo

    def sums(idx):
        k = len(idx)
        ts = np.zeros(1 << k); th = np.zeros(1 << k)
        for j, i in enumerate(idx):
            ts[1 << j: 1 << (j + 1)] = ts[: 1 << j] + s[i]
            th[1 << j: 1 << (j + 1)] = th[: 1 << j] + h[i]
        return ts, th

    ls, lh = sums(list(range(lo)))
    hs, hh = sums(list(range(lo, n)))
    best, best_mask = 0.0, 0   # the empty plan
    for m in range(1 << hi):
        tot_s = ls + hs[m]
        tot_h = lh + hh[m]
        f = tot_s - 2 * np.maximum(0.0, tot_h - cap)
        j = int(np.argmax(f))
        if f[j] > best:
            best, best_mask = float(f[j]), j | (m << lo)
    return best, [(best_mask >> i) & 1 for i in range(n)]


if __name__ == "__main__":
    cap = 6
    for path in sys.argv[1:]:
        parts = split_all(load_tasks(path))
        scores = score_parts(parts)
        t = time.time()
        best, c = exhaustive_np(parts, scores, cap)
        hrs = sum(p.hours for p, b in zip(parts, c) if b)
        print(f"{path}: {len(parts)} parts, exact best {best:.4f}, {hrs:g}h, {time.time()-t:.1f}s")
