import random, math
from multiprocessing import Pool

# Parallel Cellular (Genetic) Algorithm on a toroidal grid.
# Each cell holds one individual and mates only with its von Neumann neighbours.
# Fitness of all cells is evaluated in parallel using a pool of worker processes.
ROWS, COLS, DIM, GENS = 6, 6, 3, 60
LOW, HIGH = -5.12, 5.12

def rastrigin(x):
    return 10 * len(x) + sum(v * v - 10 * math.cos(2 * math.pi * v) for v in x)

def neighbours(r, c):
    return [((r - 1) % ROWS, c), ((r + 1) % ROWS, c),
            (r, (c - 1) % COLS), (r, (c + 1) % COLS)]

def breed(args):
    """Create the offspring of one cell (runs in a worker process)."""
    cell, mates, seed = args
    rnd = random.Random(seed)
    p2 = min(mates, key=rastrigin)                  # best neighbour
    child = [(a + b) / 2 + rnd.gauss(0, 0.3) * (rnd.random() < 0.3)
             for a, b in zip(cell, p2)]
    child = [min(max(v, LOW), HIGH) for v in child]
    return child if rastrigin(child) < rastrigin(cell) else cell

if __name__ == "__main__":
    random.seed(9)
    grid = {(r, c): [random.uniform(LOW, HIGH) for _ in range(DIM)]
            for r in range(ROWS) for c in range(COLS)}
    with Pool(processes=4) as pool:
        for g in range(GENS):
            jobs = [(grid[pos], [grid[n] for n in neighbours(*pos)], g * 1000 + i)
                    for i, pos in enumerate(grid)]
            grid = dict(zip(grid.keys(), pool.map(breed, jobs)))   # synchronous update
            if g % 10 == 0 or g == GENS - 1:
                best = min(grid.values(), key=rastrigin)
                print(f"Generation {g:2d}: best fitness = {rastrigin(best):.6f}")
    best = min(grid.values(), key=rastrigin)
    print("\nBest individual:", [round(v, 5) for v in best])
    print("Best fitness   :", round(rastrigin(best), 6))
