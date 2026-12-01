#!/usr/bin/env python3
import glob, os, time

from grafo import cargar_grafo
from algoritmos import fuerza_bruta

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))# para tener la ruta de comparar.py

REPETICIONES = 5 # cada caso se ejecuta varias veces y me quedo con la media, porque el tiempo de una sola ejecucion cambia mucho de una vez a otra
TIPOS = ["monticulo", "dial"] # las dos estructuras de la lista abierta que comparo


def leer_entrada(ruta_entrada):
    # igual que en sol-3.py pero sin comprobar el formato, porque los ejemplos ya estan bien escritos
    with open(ruta_entrada, encoding="utf-8") as f:
        lineas = []
        for linea in f:
            if linea.strip():
                lineas.append(linea.strip())
    horas, minutos = lineas[2].split(":")
    return lineas[0].upper(), lineas[1].upper(), int(horas) * 60 + int(minutos), int(lineas[3])


def main():
    salidas, aeropuertos = cargar_grafo() #cargo el grafo una sola vez para todos los casos
    print(f"{'caso':<36} {'abierta':<10} {'duracion':>10} {'nodos':>6} {'tiempo medio (ms)':>18}")
    for ruta in sorted(glob.glob(os.path.join(SCRIPT_DIR, "ejemplos", "*.in"))): #recorro todos los ejemplos de la carpeta ejemplos
        origen, destino, hora_inicio, holgura = leer_entrada(ruta)
        nombre = os.path.basename(ruta)
        if origen not in aeropuertos or destino not in aeropuertos: #los ejemplos con aeropuertos que no existen no se pueden medir
            print(f"{nombre:<36} aeropuerto que no existe, no se mide")
            continue
        for tipo in TIPOS:
            total = 0
            for i in range(REPETICIONES):
                inicio = time.perf_counter()
                vuelos, duracion, expandidos = fuerza_bruta(salidas, origen, destino, hora_inicio, holgura, tipo)
                total = total + time.perf_counter() - inicio
            if duracion is None:
                coste = "sin sol."
            else:
                coste = f"{duracion // 60}h{duracion % 60:02d}"
            print(f"{nombre:<36} {tipo:<10} {coste:>10} {expandidos:>6} {total / REPETICIONES * 1000:>18.2f}")


if __name__ == "__main__":
    main()