import csv, os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))# para tener la ruta de grafo.py


def ruta_datos(nombre):
    #el enunciado dice que los csv estan donde se ejecuta el script, si no estan ahi los busco en la carpeta del script
    if os.path.exists(nombre):
        return nombre
    return os.path.join(SCRIPT_DIR, nombre)


def cargar_grafo():
    # vecinos es un diccionario de diccionarios: vecinos[origen][destino] = km
    vecinos = {}
    with open(ruta_datos("edges.csv"), encoding="utf-8") as f:
         for fila in csv.DictReader(f): #leo cada fila como diccionario para usar el nombre de la columna
            origen = fila["origin"]
            destino = fila["destination"]
            if origen == destino: # los vuelos que vuelven al mismo aeropuerto no sirven para ninguna ruta, los descarto
                continue
            km = float(fila["haversine_km"])
            if origen not in vecinos:
                vecinos[origen] = {}
            # hay muchos vuelos entre los mismos aeropuertos pero todos tienen la misma distancia, asi que guardo solo una arista por par y el grafo es mas pequeño
            vecinos[origen][destino] = km

    # coords[aeropuerto] = (latitud, longitud), en esta parte solo sirve para comprobar que los aeropuertos de la entrada existen
    coords = {}
    with open(ruta_datos("vertices.csv"), encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            coords[fila["acronym"]] = (float(fila["latitude_deg"]), float(fila["longitude_deg"]))

    return vecinos, coords