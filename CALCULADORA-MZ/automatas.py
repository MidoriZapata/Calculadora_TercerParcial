# automatas.py
import numpy as np
import matplotlib.pyplot as plt

# --- AUTÓMATA 1D (Rápido y progresivo) ---
def automata_1d(regla=30, pasos=100, tamaño=201, pausa=0.001):
    """
    Autómata 1D de Wolfram que se dibuja de forma progresiva y rápida.
    """
    estado = np.zeros(tamaño, dtype=int)
    estado[tamaño // 2] = 1

    regla_bin = np.binary_repr(int(regla), width=8)
    matriz = np.zeros((pasos, tamaño), dtype=int)
    matriz[0] = estado

    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(matriz, cmap='inferno', interpolation='nearest', aspect='auto')
    ax.set_title(f"Autómata 1D - Regla {regla}")
    ax.set_xlabel("Celda")
    ax.set_ylabel("Paso")

    for i in range(1, pasos):
        nuevo = np.zeros_like(estado)
        for j in range(1, tamaño - 1):
            a, b, c = estado[j - 1], estado[j], estado[j + 1]
            bits = 4 * a + 2 * b + c
            nuevo[j] = int(regla_bin[7 - bits])
        estado = nuevo
        matriz[i] = estado
        im.set_data(matriz)
        plt.pause(pausa)

    plt.show()


# --- JUEGO DE LA VIDA (rápido y colorido) ---
def automata_2d(tamaño=80, pasos=200, densidad=0.2, pausa=0.001):
    """
    Juego de la Vida 2D con actualización en tiempo real y colores vivos.
    """
    matriz = np.random.rand(tamaño, tamaño) < densidad

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_title("Juego de la Vida (2D)")
    ax.axis("off")

    cmap = plt.get_cmap("turbo")
    im = ax.imshow(matriz, cmap=cmap, interpolation="nearest")

    for _ in range(pasos):
        vecinos = sum(
            np.roll(np.roll(matriz, i, 0), j, 1)
            for i in (-1, 0, 1)
            for j in (-1, 0, 1)
            if not (i == 0 and j == 0)
        )
        matriz = (vecinos == 3) | (matriz & (vecinos == 2))
        im.set_data(matriz)
        plt.pause(pausa)

    plt.show()


# --- SIMULACIÓN COVID (SIR 2D rápida) ---
def simulacion_covid_2d(tamaño=80, pasos=200, densidad_inicial=0.02,
                        p_infeccion=0.3, p_recuperacion=0.05, pausa=0.001):
    """
    Simulación COVID tipo SIR 2D: 0=Sano, 1=Infectado, 2=Recuperado.
    """
    matriz = np.zeros((tamaño, tamaño), dtype=int)
    infectados = np.random.rand(tamaño, tamaño) < densidad_inicial
    matriz[infectados] = 1

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_title("Simulación COVID (SIR)")
    ax.axis("off")

    cmap = plt.get_cmap('viridis', 3)
    im = ax.imshow(matriz, cmap=cmap, vmin=0, vmax=2, interpolation='nearest')

    for _ in range(pasos):
        vecinos_inf = sum(
            np.roll(np.roll(matriz == 1, i, 0), j, 1)
            for i in (-1, 0, 1)
            for j in (-1, 0, 1)
            if not (i == 0 and j == 0)
        )
        nueva = matriz.copy()

        # Contagio
        susceptible = matriz == 0
        prob_contagio = 1 - (1 - p_infeccion) ** vecinos_inf
        nueva[np.logical_and(susceptible, np.random.rand(tamaño, tamaño) < prob_contagio)] = 1

        # Recuperación
        nueva[np.logical_and(matriz == 1, np.random.rand(tamaño, tamaño) < p_recuperacion)] = 2

        matriz = nueva
        im.set_data(matriz)
        plt.pause(pausa)

    plt.show()
