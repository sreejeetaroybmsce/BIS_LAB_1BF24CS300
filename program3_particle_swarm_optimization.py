import random, math

# Particle Swarm Optimisation: minimise the Rastrigin function in 2-D
def rastrigin(p):
    return 10 * len(p) + sum(x * x - 10 * math.cos(2 * math.pi * x) for x in p)

DIM, N, ITERS = 2, 30, 100
W, C1, C2 = 0.7, 1.5, 1.5
LOW, HIGH = -5.12, 5.12

random.seed(3)
pos = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(N)]
vel = [[0.0] * DIM for _ in range(N)]
pbest = [p[:] for p in pos]
pbest_val = [rastrigin(p) for p in pos]
g = min(range(N), key=lambda i: pbest_val[i])
gbest, gbest_val = pbest[g][:], pbest_val[g]

for it in range(ITERS):
    for i in range(N):
        for d in range(DIM):
            r1, r2 = random.random(), random.random()
            vel[i][d] = (W * vel[i][d]
                         + C1 * r1 * (pbest[i][d] - pos[i][d])
                         + C2 * r2 * (gbest[d] - pos[i][d]))
            pos[i][d] = min(max(pos[i][d] + vel[i][d], LOW), HIGH)
        val = rastrigin(pos[i])
        if val < pbest_val[i]:
            pbest[i], pbest_val[i] = pos[i][:], val
            if val < gbest_val:
                gbest, gbest_val = pos[i][:], val
    if it % 20 == 0 or it == ITERS - 1:
        print(f"Iteration {it:3d}: best value = {gbest_val:.6f}")

print("\nBest position:", [round(x, 5) for x in gbest])
print("Best value   :", round(gbest_val, 6))
