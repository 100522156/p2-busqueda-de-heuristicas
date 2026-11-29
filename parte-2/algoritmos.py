from estado import Estado
from abierta import Abierta
from cerrada import Cerrada
from heuristica import haversine


def buscar(vecinos, origen, destino, h):
    # busqueda de mejor primero: la abierta se ordena por g + h, en A* h es la distancia en linea recta hasta el destino
    abierta = Abierta()
    cerrada = Cerrada()
    expandidos = 0 # lo cuento para comparar con la fuerza bruta en la parte 4

    inicial = Estado(origen, 0)
    abierta.insertar(inicial, inicial.g + h(origen))

    while not abierta.esta_vacia():
        actual = abierta.extraer()

        if cerrada.contiene(actual): # ya se expandio por un camino mas corto, este no sirve
            continue

        # compruebo la meta al sacar y no al generar, si no podria devolver un camino que no es el mas corto
        if actual.es_meta(destino):
            return actual.camino(), actual.g, expandidos

        cerrada.insertar(actual)
        expandidos = expandidos + 1

        # uso get porque hay aeropuertos que no tienen vuelos de salida
        for siguiente, km in vecinos.get(actual.aeropuerto, {}).items():
            hijo = Estado(siguiente, actual.g + km, actual)
            if not cerrada.contiene(hijo): # si ya esta cerrado no hace falta ni meterlo
                abierta.insertar(hijo, hijo.g + h(siguiente))

    return None, None, expandidos # se ha vaciado la abierta sin llegar al destino, no hay solucion


def a_estrella(vecinos, coords, origen, destino):
    # h = distancia en linea recta hasta el destino
    def h_haversine(aeropuerto):
        return haversine(coords, aeropuerto, destino)
    return buscar(vecinos, origen, destino, h_haversine)