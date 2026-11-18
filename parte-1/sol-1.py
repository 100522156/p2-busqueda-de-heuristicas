#!/usr/bin/env python3
import os, sys, time

from grafo import cargar_grafo
from algoritmos import fuerza_bruta, a_estrella

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))# para tener la ruta de sol-1.py

# el script solo admite dos argumentos, asi que el algoritmo se elige aqui; cambiar a "fuerza_bruta" para comparar en la parte 3
ALGORITMO = "a_estrella"


def resolver_ruta(ruta):
    #creo una funcion por si tiene ruta absoluta si no tiene le pongo la ruta del sol-1.py 
    if os.path.isabs(ruta) or os.path.dirname(ruta):
        return ruta
    return os.path.join(SCRIPT_DIR, ruta)


def leer_entrada(ruta_entrada):
    with open(ruta_entrada, encoding="utf-8") as f:
        lineas = []
        for linea in f:
            if linea.strip():
                lineas.append(linea.strip().upper())  # se guarda sin espacios y en mayusculas porque los codigos IATA del csv estan en mayusculas
    if len(lineas) < 2:
        raise ValueError("El fichero de entrada debe tener el aeropuerto de salida y el de destino")
    return lineas[0], lineas[1]


def escribir_solucion(ruta_salida, ruta, km):
    if ruta is None:
        texto = "No existe solucion\n" # el enunciado no dice que hacer si no hay ruta, asi que lo indicamos en vez de dejar el fichero vacio
    else:
        texto = f"{km:.2f}\n" + " - ".join(ruta) + "\n"
    print(texto, end="")
    with open(ruta_salida, "w", encoding="utf-8") as f: #misma informacion en pantalla y en el fichero
        f.write(texto)


def main():
    if len(sys.argv) != 3:
        sys.stderr.write("Uso: ./sol-1.py fichero-entrada fichero-salida\n")
        sys.exit(1)

    ruta_entrada = resolver_ruta(sys.argv[1])
    ruta_salida = resolver_ruta(sys.argv[2])

    origen, destino = leer_entrada(ruta_entrada)
    vecinos, coords = cargar_grafo()

    # compruebo los codigos antes de buscar, si no la heuristica fallaria al no encontrar las coordenadas
    for aeropuerto in (origen, destino):
        if aeropuerto not in coords:
            sys.exit(f"El aeropuerto {aeropuerto} no existe en vertices.csv")

    inicio = time.perf_counter() #solo mido la busqueda, la carga del csv es igual para los dos algoritmos
    if ALGORITMO == "a_estrella":
        ruta, km, expandidos = a_estrella(vecinos, coords, origen, destino)
    else:
        ruta, km, expandidos = fuerza_bruta(vecinos, origen, destino)
    tiempo = time.perf_counter() - inicio

    escribir_solucion(ruta_salida, ruta, km)

    # las estadisticas van por stderr para no mezclarlas con la solucion
    sys.stderr.write(f"{ALGORITMO}: {expandidos} nodos expandidos, {tiempo:.4f} s\n")


if __name__ == "__main__":
    main()