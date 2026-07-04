import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import random


def simulate_idea_diffusion(N, T, epsilon, mu, title):
    """
    Symuluje rozprzestrzenianie się idei w społeczeństwie (Model Deffuanta).

    Parametry:
    N - liczba agentów
    T - liczba iteracji symulacji
    epsilon - próg zaufania - im mniejszy tym społeczeństwo bardziej zamknięte
    mu - współczynnik konwergencji (podatność na zmianę w jednym kroku)
    title - tytuł do wygenerowania wykresu
    """

    # 1. Inicjalizacja: Tworze graf społeczny i nadaje początkowe opinie
    # Używam grafu losowego Erdősa-Rényiego jako uproszczonej sieci znajomości
    G = nx.erdos_renyi_graph(N, 0.1)

    # Przechowuje historię opinii do wykresu
    opinion_history = np.zeros((T, N))

    # Losowe opinie od 0.0 do 1.0 (np. 0-skrajna prawica, 1-skrajna lewica, lub "nie lubi idei" vs "lubi")
    opinions = np.random.rand(N)

    # Główna pętla czasowa symulacji
    for t in range(T):
        # Aktualny stan opinii zapisuje w logach
        opinion_history[t] = opinions.copy()

        # Wybieram losowo węzeł i jednego z jego sąsiadów
        # Zabezpieczenie na wypadek wylosowania izolowanego węzła
        u = random.randint(0, N - 1)
        neighbors = list(G.neighbors(u))

        if len(neighbors) > 0:
            v = random.choice(neighbors)  # Wybierz krawędź ze zbioru

            # Oblicz różnicę opinii
            diff = abs(opinions[u] - opinions[v])

            # Jeśli opinie są dostatecznie blisko siebie, następuje dialog i wymiana idei
            if diff <= epsilon:
                # Obaj agenci modyfikują pogląd pod swoim wpływem
                opinions[u] = opinions[u] + mu * (opinions[v] - opinions[u])
                opinions[v] = opinions[v] + mu * (opinions[u] - opinions[v])
            # w przeciwnym razie pozostają bez zmian 

    # Wyrysowanie wykresu
    plt.figure(figsize=(10, 6))
    for i in range(N):
        plt.plot(range(T), opinion_history[:, i], color='black', alpha=0.1, linewidth=0.5)

    plt.title(title)
    plt.xlabel('Kroki czasowe (Iteracje)')
    plt.ylabel('Poziom poparcia dla idei / Opinia')
    plt.ylim(0, 1)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.show()


# 1. Scenariusz Konsensusu (Wysoka tolerancja społeczeństwa)
simulate_idea_diffusion(N=100, T=5000, epsilon=0.5, mu=0.3,
                        title="Rysunek 1: Osiąganie konsensusu dla progu zaufania ε = 0.5")

# 2. Scenariusz Polaryzacji (Niska tolerancja społeczeństwa)
simulate_idea_diffusion(N=100, T=5000, epsilon=0.15, mu=0.3,
                        title="Rysunek 2: Rozpad na bańki informacyjne przy spadku ε = 0.15")
