import random
from gawain.fitness import fitness

CONFIG = {
    "population_size": 100,
    "generations": 200,
    "mutation_rate": 0.03,   # chance each bit flips
    "crossover_rate": 0.9,
    "elite": 2,              # best plans copied unchanged
    "tournament": 3,         # plans compared per selection
    "seed": None,
}


def run_ga(parts, scores, cap, config=CONFIG, rng=None):
    rng = rng or random.Random(config["seed"])
    n = len(parts)
    size = config["population_size"]
    pop = [[rng.randint(0, 1) for _ in range(n)] for _ in range(size)]
    best, best_fit, history = None, float("-inf"), []

    for _ in range(config["generations"]):
        fits = [fitness(c, parts, scores, cap) for c in pop]
        order = sorted(range(size), key=lambda i: -fits[i])
        if fits[order[0]] > best_fit:
            best_fit, best = fits[order[0]], pop[order[0]][:]
        history.append(best_fit)

        new = [pop[i][:] for i in order[:config["elite"]]]
        while len(new) < size:
            p1 = _tournament(pop, fits, config["tournament"], rng)
            p2 = _tournament(pop, fits, config["tournament"], rng)
            if rng.random() < config["crossover_rate"] and n > 1:
                cut = rng.randint(1, n - 1)
                child = p1[:cut] + p2[cut:]
            else:
                child = p1[:]
            child = [1 - b if rng.random() < config["mutation_rate"] else b for b in child]
            new.append(child)
        pop = new

    return best, best_fit, history


def _tournament(pop, fits, k, rng):
    picks = rng.sample(range(len(pop)), k)
    return pop[max(picks, key=lambda i: fits[i])]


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
        best, fit, _ = run_ga(parts, scores, 6)
        hrs = sum(p.hours for p, b in zip(parts, best) if b)
        print(f"\n{path}: {len(parts)} parts, GA best {fit:.4f}, {hrs}h, {time.time() - t:.2f}s")
        for p, b in zip(parts, best):
            if b:
                print(f"  {p.name} | {p.hours}h")