# algo_genetique.py
import random


# CROISEMENTS

def croisement_simple(p1, p2):
    """Croisement à un point (ordre conservé)"""
    n = len(p1)
    cut = random.randint(1, n - 2)
    enfant = p1[:cut] + [x for x in p2 if x not in p1[:cut]]
    return enfant

def croisement_double(p1, p2):
    """Croisement à deux points"""
    n = len(p1)
    a, b = sorted(random.sample(range(n), 2))
    segment = p1[a:b + 1]
    reste = [x for x in p2 if x not in segment]
    return reste[:a] + segment + reste[a:]

def croisement_uniforme(p1, p2):
    """Croisement uniforme avec masque aléatoire"""
    n = len(p1)
    mask = [random.choice([0, 1]) for _ in range(n)]
    child = [-1] * n
    for i in range(n):
        if mask[i] == 1:
            child[i] = p1[i]
    fill = [x for x in p2 if x not in child]
    k = 0
    for i in range(n):
        if child[i] == -1:
            child[i] = fill[k]
            k += 1
    return child


# MUTATION

def mutation_inversion(ind):
    """Mutation par inversion de segment"""
    a, b = sorted(random.sample(range(len(ind)), 2))
    ind[a:b + 1] = reversed(ind[a:b + 1])
    return ind
