import random

def selection_par_rang(population, durees):


    population_triee = sorted(population, key=lambda individu: calculer_makespan(individu, durees))
    taille = len(population_triee)


    scores_rang = [taille - rang for rang in range(taille)]


    somme_scores = sum(scores_rang)
    probabilites = [score / somme_scores for score in scores_rang]


    tirage = random.random()
    cumul = 0
    for i, proba in enumerate(probabilites):
        cumul += proba
        if tirage <= cumul:
            return population_triee[i][:]


    return population_triee[-1][:]
