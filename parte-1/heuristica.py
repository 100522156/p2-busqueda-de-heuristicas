import math

RADIO_TIERRA = 6371.0088 # el mismo radio que usa el README para la columna haversine_km, si uso otro la heuristica podria salir mayor que la distancia real y dejaria de ser admisible


def haversine(coords, a, b):
    # distancia en linea recta (sobre la esfera) entre los aeropuertos a y b
    lat1, lon1 = coords[a]
    lat2, lon2 = coords[b]
    # la formula trabaja en radianes y las coordenadas del csv vienen en grados
    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    x = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * RADIO_TIERRA * math.asin(math.sqrt(x))