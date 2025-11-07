# selection_roulette.py
import random

def selection_roulette(pop, fitnesses):
    total = sum(fitnesses)
    if total == 0:
        return random.choice(pop)[:]
    probs = [f / total for f in fitnesses]
    r = random.random()
    cumul = 0.0
    for i, p in enumerate(probs):
        cumul += p
        if r <= cumul:
            return pop[i][:]
    return pop[-1][:]
