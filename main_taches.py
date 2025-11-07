
from algo_genetique import *
from selection_roulette import selection_roulette
from selection_rang import selection_rang
from recuit_simule import recuit_simule_ordonnancement
from recherche_tabou_ordonnancement import recherche_tabou_ordonnancement
import random

def calculer_sum_completion(ordre, durees):
    total, cumul = 0, 0
    for t in ordre:
        cumul += durees[t]
        total += cumul
    return total

def fitness(ind, durees):
    val = calculer_sum_completion(ind, durees)
    return 1.0 / val if val > 0 else 1e9

def generer_population(n, pop_size):
    return [random.sample(range(n), n) for _ in range(pop_size)]

def algo_genetique(durees, selection_fct, methode_croisement, methode_mutation, label,
                   pop_size=60, generations=100, taux_croisement=0.8, taux_mutation=0.2,
                   elitisme=True, seed=None):
    if seed:
        random.seed(seed)

    n = len(durees)
    pop = generer_population(n, pop_size)
    best, best_val = None, float('inf')

    print(f"\n=== {label} ===")
    print(f"Croisement: {methode_croisement.__name__}, Mutation: {methode_mutation.__name__}")

    for g in range(1, generations + 1):
        valeurs = [calculer_sum_completion(ind, durees) for ind in pop]
        fitnesses = [fitness(ind, durees) for ind in pop]

        for ind, val in zip(pop, valeurs):
            if val < best_val:
                best, best_val = ind[:], val
                print(f"→ Génération {g} | Nouvelle meilleure solution : {best_val}")

        new_pop = []
        if elitisme:
            best_idx = valeurs.index(min(valeurs))
            new_pop.append(pop[best_idx][:])

        while len(new_pop) < pop_size:
            p1 = selection_fct(pop, fitnesses)
            p2 = selection_fct(pop, fitnesses)
            child = p1[:]
            if random.random() < taux_croisement:
                child = methode_croisement(p1, p2)
            if random.random() < taux_mutation:
                child = methode_mutation(child)
            new_pop.append(child)

        pop = new_pop

    print(f"Résultat final ({label}) : {best_val}")
    return best, best_val


# MAIN - COMPARAISON

if __name__ == "__main__":
    durees = [12, 7, 4, 10, 8, 5, 9, 6, 11, 3]

    # GA Roulette
    best1, val1 = algo_genetique(
        durees, selection_roulette, croisement_double, mutation_inversion,
        "AG Roulette", pop_size=80, generations=120, seed=42
    )

    # GA Rang
    best2, val2 = algo_genetique(
        durees, selection_rang, croisement_uniforme, mutation_inversion,
        "AG Rang", pop_size=80, generations=120, seed=42
    )

    # Recuit simulé
    best3, val3 = recuit_simule_ordonnancement(durees)

    # Recherche Tabou
    best4, val4 = recherche_tabou_ordonnancement(durees)

    print("\n COMPARAISON FINALE ")
    print(f"GA Roulette   → {val1} | Ordre : {best1}")
    print(f"GA Rang       → {val2} | Ordre : {best2}")
    print(f"Recuit Simulé → {val3} | Ordre : {best3}")
    print(f"Recherche Tabou → {val4} | Ordre : {best4}")
