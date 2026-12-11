import random, math

# Genetic Algorithm: maximise f(x) = x*sin(10*pi*x) + 1 on [-1, 2]
LOW, HIGH = -1.0, 2.0
BITS = 22
POP, GENS = 40, 60
PC, PM = 0.8, 0.01

def decode(chrom):
    val = int("".join(map(str, chrom)), 2)
    return LOW + val * (HIGH - LOW) / (2 ** BITS - 1)

def fitness(chrom):
    x = decode(chrom)
    return x * math.sin(10 * math.pi * x) + 1

def tournament(pop, k=3):
    return max(random.sample(pop, k), key=fitness)

def crossover(p1, p2):
    if random.random() < PC:
        cut = random.randint(1, BITS - 1)
        return p1[:cut] + p2[cut:], p2[:cut] + p1[cut:]
    return p1[:], p2[:]

def mutate(c):
    return [1 - b if random.random() < PM else b for b in c]

random.seed(1)
pop = [[random.randint(0, 1) for _ in range(BITS)] for _ in range(POP)]
for g in range(GENS):
    best = max(pop, key=fitness)
    new = [best[:]]                          # elitism
    while len(new) < POP:
        c1, c2 = crossover(tournament(pop), tournament(pop))
        new += [mutate(c1), mutate(c2)]
    pop = new[:POP]
    if g % 10 == 0 or g == GENS - 1:
        print(f"Generation {g:2d}: best x = {decode(best):.5f}, f(x) = {fitness(best):.5f}")

best = max(pop, key=fitness)
print(f"\nBest solution: x = {decode(best):.5f}, f(x) = {fitness(best):.5f}")
