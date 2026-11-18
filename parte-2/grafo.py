import csv, os
from datetime import datetime, timezone

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))# para tener la ruta de grafo.py

# todas las horas se pasan a minutos desde el 1 de diciembre a las 00:00 UTC, asi comparar y sumar horas es aritmetica simple
INICIO_DIA = datetime(2022, 12, 1, tzinfo=timezone.utc)


def ruta_datos(nombre):
    #el enunciado dice que los csv estan donde se ejecuta el script, si no estan ahi los busco en la carpeta del script
    if os.path.exists(nombre):
        return nombre
    return os.path.join(SCRIPT_DIR, nombre)


def convertir_hora(texto):
    # el csv trae las horas en formato ISO acabado en Z (UTC), lo cambio por +00:00 para que lo entienda fromisoformat
    fecha = datetime.fromisoformat(texto.replace("Z", "+00:00"))
    return int((fecha - INICIO_DIA).total_seconds() // 60) #me quedo con los minutos enteros porque la salida se muestra en HH:MM


def cargar_grafo():
    # salidas[origen] = lista de vuelos (salida, llegada, destino, callsign, aerolinea) ordenada por hora de salida
    salidas = {}
    with open(ruta_datos("edges.csv"), encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            origen = fila["origin"]
            # aqui no puedo juntar los vuelos de un mismo par como en la parte 1, porque cada uno sale a una hora distinta
            vuelo = (convertir_hora(fila["departure_time_utc"]), convertir_hora(fila["arrival_time_utc"]),
                     fila["destination"], fila["callsign"], fila["airline_name"])
            if origen not in salidas:
                salidas[origen] = []
            salidas[origen].append(vuelo)

    for origen in salidas:
        salidas[origen].sort() # ordenados por hora de salida, que es lo primero de cada tupla

    # solo necesito los codigos de los aeropuertos para comprobar que los de la entrada existen
    aeropuertos = set()
    with open(ruta_datos("vertices.csv"), encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            aeropuertos.add(fila["acronym"])

    return salidas, aeropuertos