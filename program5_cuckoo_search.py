import random, math

# Cuckoo Search (with Levy flights): minimise the Sphere function
def sphere(x):
    return sum(v * v for v in x)

DIM, N, ITERS = 5, 25, 200
PA, ALPHA, BETA = 0.25, 0.01, 1.5
LOW, HIGH = -10.0, 10.0

def levy_step():
    sigma = (math.gamma(1 + BETA) * math.sin(math.pi * BETA / 2) /
             (math.gamma((1 + BETA) / 2) * BETA * 2 ** ((BETA - 1) / 2))) ** (1 / BETA)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / abs(v) ** (1 / BETA)

def clip(x):
    return [min(max(v, LOW), HIGH) for v in x]

random.seed(11)
nests = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(N)]
fit = [sphere(n) for n in nests]

for it in range(ITERS):
    best = nests[fit.index(min(fit))]
    for i in range(N):                              # Levy flight -> new cuckoo egg
        new = clip([nests[i][d] + ALPHA * levy_step() * (nests[i][d] - best[d]) * 100
                    + 0.01 * random.gauss(0, 1) for d in range(DIM)])
        j = random.randrange(N)                     # compare with a random nest
        f_new = sphere(new)
        if f_new < fit[j]:
            nests[j], fit[j] = new, f_new
    k = int(PA * N)                                 # abandon worst nests
    for idx in sorted(range(N), key=lambda i: fit[i], reverse=True)[:k]:
        a, b = random.sample(nests, 2)
        new = clip([nests[idx][d] + random.random() * (a[d] - b[d]) for d in range(DIM)])
        if sphere(new) < fit[idx]:
            nests[idx], fit[idx] = new, sphere(new)
    if it % 40 == 0 or it == ITERS - 1:
        print(f"Iteration {it:3d}: best fitness = {min(fit):.8f}")

b = fit.index(min(fit))
print("\nBest nest   :", [round(v, 5) for v in nests[b]])
print("Best fitness:", min(fit))
