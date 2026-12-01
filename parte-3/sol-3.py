#!/usr/bin/env python3
import os, sys, time

from grafo import cargar_grafo
from algoritmos import fuerza_bruta

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))# para tener la ruta de sol-3.py

# estructura de la lista abierta: "monticulo" o "dial"; dejo la que sale mas rapida con comparar.py
ABIERTA = "dial"


def resolver_ruta(ruta):
    #creo una funcion por si tiene ruta absoluta si no tiene le pongo la ruta del sol-3.py 
    if os.path.isabs(ruta) or os.path.dirname(ruta):#uso isabs por si es una ruta absoluta y dirname por si lleva una carpeta
        return ruta
    return os.path.join(SCRIPT_DIR, ruta)#si es solo un nombre de fichero lo busco en la carpeta del script, como dice el enunciado


def leer_entrada(ruta_entrada):
    with open(ruta_entrada, encoding="utf-8") as f:
        lineas = []#guardo las lineas utiles 
        for linea in f:
            if linea.strip():#si la linea esta vacia la salto, asi una linea en blanco al final no da problemas
                lineas.append(linea.strip())  # se guarda sin espacios ni saltos de linea
    if len(lineas) < 4:
        sys.exit("El fichero de entrada debe tener aeropuerto de salida, destino, hora de inicio (HH:MM) y holgura en minutos")

    origen = lineas[0].upper() # los codigos IATA del csv estan en mayusculas
    destino = lineas[1].upper()

    # compruebo el formato de la hora antes de convertirla, si no un fichero mal escrito daria un error de python poco claro
    trozos = lineas[2].split(":")#divido en dos la hora 
    #confirmo que sean numeros
    if len(trozos) != 2 or not trozos[0].isdigit() or not trozos[1].isdigit():
        sys.exit(f"Hora de inicio no valida: {lineas[2]} (formato HH:MM)")
    #paso a entero la hora y compruebo
    horas = int(trozos[0])
    minutos = int(trozos[1])
    if horas > 23 or minutos > 59:
        sys.exit(f"Hora de inicio no valida: {lineas[2]}")

    if not lineas[3].isdigit(): # isdigit ya descarta negativos y decimales
        sys.exit(f"Holgura no valida: {lineas[3]} (minutos enteros no negativos)")

    return origen, destino, horas * 60 + minutos, int(lineas[3])


def formato_hora(minutos):
    #el enunciado pide HH:MM, asi que quito los dias completos con el modulo %
    minutos = minutos % 1440
    return f"{minutos // 60:02d}:{minutos % 60:02d}"


def escribir_solucion(ruta_salida, vuelos, origen):
    if vuelos is None:
        texto = "No existe solucion\n" # el enunciado no dice que hacer si no hay ruta, asi que lo indicamos en vez de dejar el fichero vacio
    elif len(vuelos) == 0:
        texto = f"Origen y destino coinciden ({origen}), no hace falta ningun vuelo\n"
    else:
        texto = ""
        for origen_vuelo, destino_vuelo, salida, llegada, callsign, aerolinea in vuelos:
            texto = texto + f"{origen_vuelo} - {destino_vuelo} {callsign} {formato_hora(salida)} - {formato_hora(llegada)}\n" # la profesora me confirmo que solo va el callsign
    print(texto, end="")
    with open(ruta_salida, "w", encoding="utf-8") as f: #misma informacion en pantalla y en el fichero
        f.write(texto)


def main():
    if len(sys.argv) != 3:
        sys.stderr.write("Uso: ./sol-3.py fichero-entrada fichero-salida\n")
        sys.exit(1)

    ruta_entrada = resolver_ruta(sys.argv[1])
    ruta_salida = resolver_ruta(sys.argv[2])

    origen, destino, hora_inicio, holgura = leer_entrada(ruta_entrada)
    salidas, aeropuertos = cargar_grafo()

    #compruebo que los aeropuertos existen antes de nada
    for aeropuerto in (origen, destino):
        if aeropuerto not in aeropuertos:
            sys.exit(f"El aeropuerto {aeropuerto} no existe en vertices.csv")

    inicio = time.perf_counter() #miro la hora justo antes de buscar y la resto despues, asi solo mido la busqueda y no la carga del csv
    vuelos, duracion, expandidos = fuerza_bruta(salidas, origen, destino, hora_inicio, holgura, ABIERTA)
    tiempo = time.perf_counter() - inicio

    escribir_solucion(ruta_salida, vuelos, origen)

    # las estadisticas van por stderr para no mezclarlas con la solucion
    if duracion is not None:
        sys.stderr.write(f"duracion del viaje: {duracion // 60}h {duracion % 60}min, ")
    sys.stderr.write(f"{expandidos} nodos expandidos, {tiempo:.4f} s\n")


if __name__ == "__main__":
    main()