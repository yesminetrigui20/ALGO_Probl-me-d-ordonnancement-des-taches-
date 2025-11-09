# -*- coding: utf-8 -*-
import random
import math
import matplotlib.pyplot as plt

#  UTILITAIRES
def calculer_makespan(ordre, durees):
    return sum(durees[i] for i in ordre)

def generer_solution_initiale(nb_taches):
    sol = list(range(nb_taches))
    random.shuffle(sol)
    return sol

def voisin(sol):
    v = sol[:]
    i, j = random.sample(range(len(sol)), 2)
    v[i], v[j] = v[j], v[i]
    return v

#  RECUIRT SIMULÉ
def recuit_simule(durees, T_init=100, refroid=0.995, nb_iter=2000):
    sol = generer_solution_initiale(len(durees))
    best = sol[:]
    cout = calculer_makespan(sol, durees)
    best_cout = cout
    T = T_init

    print("\n=== Recuit Simulé ===")
    for i in range(nb_iter):
        v = voisin(sol)
        nv = calculer_makespan(v, durees)
        if nv < cout or random.random() < math.exp(-(nv - cout) / T):
            sol = v
            cout = nv
            if cout < best_cout:
                best = sol[:]
                best_cout = cout
        T *= refroid

    return best, best_cout

# RECHERCHE TABOU
def recherche_tabou(durees, nb_iter=200, taille_tabou=10):
    sol = generer_solution_initiale(len(durees))
    best = sol[:]
    best_cout = calculer_makespan(sol, durees)
    tabou = []

    print("\n Recherche Tabou ")
    for _ in range(nb_iter):
        voisins = [voisin(sol) for _ in range(30)]
        voisins = [(v, calculer_makespan(v, durees)) for v in voisins if v not in tabou]
        if not voisins:
            continue
        v, cout_v = min(voisins, key=lambda x: x[1])
        if cout_v < best_cout:
            best = v[:]
            best_cout = cout_v
        sol = v[:]
        tabou.append(v)
        if len(tabou) > taille_tabou:
            tabou.pop(0)

    return best, best_cout

# ----------------------------- ALGO GENETIQUE SIMPLE -----------------------------
def algo_genetique(durees, nb_gen=100, taille_pop=10):
    def generer_population():
        return [generer_solution_initiale(len(durees)) for _ in range(taille_pop)]

    def fitness(sol):
        return 1 / (1 + calculer_makespan(sol, durees))

    def selection(pop):
        total = sum(fitness(p) for p in pop)
        r = random.uniform(0, total)
        cumul = 0
        for p in pop:
            cumul += fitness(p)
            if cumul >= r:
                return p
        return pop[-1]

    def croisement(p1, p2):
        a, b = sorted(random.sample(range(len(p1)), 2))
        enfant = [None]*len(p1)
        enfant[a:b] = p1[a:b]
        p2_items = [x for x in p2 if x not in enfant]
        j = 0
        for i in range(len(p1)):
            if enfant[i] is None:
                enfant[i] = p2_items[j]
                j += 1
        return enfant

    def mutation(sol, prob=0.2):
        if random.random() < prob:
            i, j = random.sample(range(len(sol)), 2)
            sol[i], sol[j] = sol[j], sol[i]
        return sol

    pop = generer_population()
    best = min(pop, key=lambda x: calculer_makespan(x, durees))
    best_cout = calculer_makespan(best, durees)

    for _ in range(nb_gen):
        new_pop = []
        for _ in range(taille_pop):
            p1, p2 = selection(pop), selection(pop)
            enfant = croisement(p1, p2)
            enfant = mutation(enfant)
            new_pop.append(enfant)
        pop = new_pop
        candidat = min(pop, key=lambda x: calculer_makespan(x, durees))
        if calculer_makespan(candidat, durees) < best_cout:
            best = candidat
            best_cout = calculer_makespan(candidat, durees)

    return best, best_cout

# ----------------------------- AFFICHAGE GANTT -----------------------------
def afficher_gantt(ordre, durees):
    fig, ax = plt.subplots(figsize=(10, 5))
    start = 0
    colors = plt.cm.tab20.colors

    for i, t in enumerate(ordre):
        duree = durees[t]
        ax.barh(y=f"Tâche {t}", width=duree, left=start,
                color=colors[i % len(colors)], edgecolor="black", height=0.5)
        ax.text(start + duree / 2, i, f"T{t} ({duree})", ha='center', va='center', color='white', fontsize=10)
        start += duree

    ax.set_xlabel("Temps", fontsize=12)
    ax.set_ylabel("Tâches", fontsize=12)
    ax.set_title("Ordonnancement - Diagramme de Gantt", fontsize=14, color='#007BFF')
    plt.tight_layout()
    plt.show()

#  SIMULATION INTERACTIVE
def lancer_simulation():
    print("=== SIMULATION D'ORDONNANCEMENT ===\n")

    # Choix du nombre de tâches
    nb_taches = int(input("Entrez le nombre de tâches (ex: 10) : "))

    # Choix de l’algorithme
    print("\nChoisissez l'algorithme :")
    print("1. Algorithme génétique")
    print("2. Recuit simulé")
    print("3. Recherche tabou")
    choix = input(" Entrez le numéro de l’algorithme : ")

    algo = "genetique"
    if choix == "2":
        algo = "recuit"
    elif choix == "3":
        algo = "tabou"

    # Choix du nombre d'itérations
    iterations = int(input("\n➡️ Nombre d’itérations (ex: 200) : "))

    # Génération des durées
    durees = [random.randint(2, 10) for _ in range(nb_taches)]
    print(f"\nDurées des tâches : {durees}")

    # Exécution selon le choix
    if algo == "recuit":
        ordre, cout = recuit_simule(durees, nb_iter=iterations)
    elif algo == "tabou":
        ordre, cout = recherche_tabou(durees, nb_iter=iterations)
    else:
        ordre, cout = algo_genetique(durees, nb_gen=iterations)

    print(f"\n Résultat final \nOrdre optimal : {ordre}\nTemps total : {cout}")
    afficher_gantt(ordre, durees)

# LANCEMENT
if __name__ == "__main__":
    lancer_simulation()
