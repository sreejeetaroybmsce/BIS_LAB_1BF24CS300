import random, math

# Ant Colony Optimisation (Ant System) for the Travelling Salesman Problem
random.seed(5)
N_CITIES, N_ANTS, ITERS = 10, 20, 100
ALPHA, BETA, RHO, Q = 1.0, 3.0, 0.5, 100

cities = [(random.randint(0, 100), random.randint(0, 100)) for _ in range(N_CITIES)]
dist = [[math.dist(a, b) for b in cities] for a in cities]
tau = [[1.0] * N_CITIES for _ in range(N_CITIES)]

def tour_length(t):
    return sum(dist[t[i]][t[(i + 1) % N_CITIES]] for i in range(N_CITIES))

def build_tour():
    cur = random.randrange(N_CITIES)
    tour, left = [cur], set(range(N_CITIES)) - {cur}
    while left:
        cand = list(left)
        w = [(tau[cur][j] ** ALPHA) * ((1 / dist[cur][j]) ** BETA) for j in cand]
        cur = random.choices(cand, weights=w)[0]
        tour.append(cur)
        left.remove(cur)
    return tour

best_tour, best_len = None, float("inf")
for it in range(ITERS):
    tours = [build_tour() for _ in range(N_ANTS)]
    for i in range(N_CITIES):                       # evaporation
        for j in range(N_CITIES):
            tau[i][j] *= (1 - RHO)
    for t in tours:                                 # pheromone deposit
        L = tour_length(t)
        if L < best_len:
            best_tour, best_len = t[:], L
        for i in range(N_CITIES):
            a, b = t[i], t[(i + 1) % N_CITIES]
            tau[a][b] += Q / L
            tau[b][a] += Q / L
    if it % 20 == 0 or it == ITERS - 1:
        print(f"Iteration {it:3d}: best tour length = {best_len:.3f}")

print("\nBest tour  :", " -> ".join(map(str, best_tour + [best_tour[0]])))
print("Tour length:", round(best_len, 3))
