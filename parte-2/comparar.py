#!/usr/bin/env python3
import glob, os, time

from grafo import cargar_grafo
from algoritmos import a_estrella

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))# para tener la ruta de comparar.py

REPETICIONES = 5 # cada caso se ejecuta varias veces y me quedo con la media, porque el tiempo de una sola ejecucion cambia mucho de una vez a otra
TIPOS = ["monticulo", "dial"] # las dos estructuras de la lista abierta que comparo


def leer_entrada(ruta_entrada):
    # igual que en sol-2.py, aeropuerto de salida y de destino en mayusculas
    with open(ruta_entrada, encoding="utf-8") as f:
        lineas = []
        for linea in f:
            if linea.strip():
                lineas.append(linea.strip().upper())
    return lineas[0], lineas[1]


def main():
    vecinos, coords = cargar_grafo() #cargo el grafo una sola vez para todos los casos
    print(f"{'caso':<36} {'abierta':<10} {'km':>10} {'nodos':>6} {'tiempo medio (ms)':>18}")
    for ruta in sorted(glob.glob(os.path.join(SCRIPT_DIR, "ejemplos", "*.in"))): #recorro todos los ejemplos de la carpeta ejemplos
        origen, destino = leer_entrada(ruta)
        nombre = os.path.basename(ruta)
        if origen not in coords or destino not in coords: #los ejemplos con aeropuertos que no existen no se pueden medir
            print(f"{nombre:<36} aeropuerto que no existe, no se mide")
            continue
        for tipo in TIPOS:
            total = 0
            for i in range(REPETICIONES):
                inicio = time.perf_counter()
                ruta_sol, km, expandidos = a_estrella(vecinos, coords, origen, destino, tipo)
                total = total + time.perf_counter() - inicio
            if km is None:
                coste = "sin sol."
            else:
                coste = f"{km:.2f}"
            print(f"{nombre:<36} {tipo:<10} {coste:>10} {expandidos:>6} {total / REPETICIONES * 1000:>18.2f}")


if __name__ == "__main__":
    main()