# selection_rang.py
import random

def selection_rang(pop, fitnesses):
    idx_sorted = sorted(range(len(pop)), key=lambda i: fitnesses[i])
    n = len(pop)
    rangs = [0] * n
    for rank, idx in enumerate(idx_sorted, start=1):
        rangs[idx] = rank
    total = sum(rangs)
    probs = [r / total for r in rangs]
    r = random.random()
    cumul = 0.0
    for i, p in enumerate(probs):
        cumul += p
        if r <= cumul:
            return pop[i][:]
    return pop[-1][:]
