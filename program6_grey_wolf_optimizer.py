import random

# Grey Wolf Optimizer: minimise the Sphere function
def sphere(x):
    return sum(v * v for v in x)

DIM, N, ITERS = 5, 30, 150
LOW, HIGH = -10.0, 10.0

random.seed(21)
wolves = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(N)]

for t in range(ITERS):
    ranked = sorted(wolves, key=sphere)
    alpha, beta, delta = ranked[0][:], ranked[1][:], ranked[2][:]
    a = 2 - 2 * t / ITERS                           # decreases linearly 2 -> 0
    for i in range(N):
        for d in range(DIM):
            X = []
            for leader in (alpha, beta, delta):
                A = 2 * a * random.random() - a
                C = 2 * random.random()
                D = abs(C * leader[d] - wolves[i][d])
                X.append(leader[d] - A * D)
            wolves[i][d] = min(max(sum(X) / 3, LOW), HIGH)
    if t % 30 == 0 or t == ITERS - 1:
        print(f"Iteration {t:3d}: alpha fitness = {sphere(alpha):.10f}")

best = min(wolves, key=sphere)
print("\nBest position:", [round(v, 6) for v in best])
print("Best fitness :", sphere(best))
