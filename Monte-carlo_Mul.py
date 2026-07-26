import random
import time
import multiprocessing

N = 5000000

def simulacion(n):
    criticos = 0

    for _ in range(n):

        demanda_base = random.gauss(1000, 120)

        variacion = random.uniform(-100, 250)

        if random.random() < 0.05:
            evento = random.uniform(300, 800)
        else:
            evento = 0

        demanda = demanda_base + variacion + evento

        if demanda > 1400:
            criticos += 1

    return criticos


if __name__ == "__main__":

    procesos = 8     

    simulaciones_proceso = N // procesos

    trabajos = [simulaciones_proceso] * procesos

    # Si sobran simulaciones, se agregan al último proceso
    trabajos[-1] += N % procesos

    inicio = time.perf_counter()

    with multiprocessing.Pool(processes=procesos) as pool:
        resultados = pool.map(simulacion, trabajos)

    casos = sum(resultados)

    fin = time.perf_counter()

    probabilidad = casos / N

    print("Procesos:", procesos)
    print("Simulaciones:", N)
    print("Casos críticos:", casos)
    print("Probabilidad:", probabilidad)
    print(f"Tiempo: {fin - inicio:.3f} segundos")