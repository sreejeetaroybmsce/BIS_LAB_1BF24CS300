import random, operator

# Gene Expression Programming: evolve an expression that fits y = x^2 + x + 1
FUNCS = {'+': operator.add, '-': operator.sub, '*': operator.mul}
TERMS = ['x', '1', '2']
HEAD = 7
TAIL = HEAD * (2 - 1) + 1           # h*(n_max - 1) + 1, n_max = 2 arguments
LENGTH = HEAD + TAIL
POP, GENS = 60, 80
PM, PC = 0.08, 0.7
DATA = [(x, x * x + x + 1) for x in range(-10, 11)]

def random_gene(i):
    if i < HEAD:
        return random.choice(list(FUNCS) + TERMS)
    return random.choice(TERMS)

def random_chrom():
    return [random_gene(i) for i in range(LENGTH)]

def express(chrom):
    """Build the expression tree from the K-expression (breadth-first reading)."""
    nodes = [[chrom[0], []]]
    level, idx = [nodes[0]], 1
    while level:
        nxt = []
        for node in level:
            if node[0] in FUNCS:
                for _ in range(2):
                    child = [chrom[idx], []]
                    idx += 1
                    node[1].append(child)
                    nxt.append(child)
        level = nxt
    return nodes[0]

def evaluate(node, x):
    sym, kids = node
    if sym == 'x':
        return x
    if sym in TERMS:
        return int(sym)
    return FUNCS[sym](evaluate(kids[0], x), evaluate(kids[1], x))

def to_str(node):
    sym, kids = node
    return sym if not kids else f"({to_str(kids[0])} {sym} {to_str(kids[1])})"

def error(chrom):
    tree = express(chrom)
    return sum((evaluate(tree, x) - y) ** 2 for x, y in DATA) / len(DATA)

def mutate(c):
    return [random_gene(i) if random.random() < PM else g for i, g in enumerate(c)]

def crossover(a, b):
    if random.random() < PC:
        cut = random.randint(1, LENGTH - 1)
        return a[:cut] + b[cut:], b[:cut] + a[cut:]
    return a[:], b[:]

def select(pop):
    return min(random.sample(pop, 3), key=error)

random.seed(7)
pop = [random_chrom() for _ in range(POP)]
for g in range(GENS):
    best = min(pop, key=error)
    if g % 10 == 0:
        print(f"Generation {g:2d}: MSE = {error(best):10.3f}")
    if error(best) == 0:
        print(f"Generation {g:2d}: MSE = 0 (exact fit found)")
        break
    new = [best[:]]
    while len(new) < POP:
        a, b = crossover(select(pop), select(pop))
        new += [mutate(a), mutate(b)]
    pop = new[:POP]

best = min(pop, key=error)
print("\nBest chromosome :", "".join(best))
print("Expression      :", to_str(express(best)))
print("MSE             :", error(best))
