import math

from estado import Estado
from abierta import Abierta, AbiertaDial
from cerrada import Cerrada


def buscar(vecinos, origen, destino, h, tipo_abierta):
    # busqueda de mejor primero: la abierta se ordena por g + h; en fuerza bruta h vale 0 y queda coste uniforme
    # elijo la estructura de la lista abierta, las dos tienen los mismos metodos asi que el resto de la busqueda no cambia
    if tipo_abierta == "dial":
        abierta = AbiertaDial()
    else:
        abierta = Abierta()
    cerrada = Cerrada()
    expandidos = 0 # lo cuento para comparar con la busqueda heuristica en la parte 4

    def prioridad(g, aeropuerto):
        # dial necesita prioridades enteras, asi que paso los km a metros (el csv trae 3 decimales, asi que los metros son exactos)
        # en fuerza bruta h vale 0, asi que la prioridad es solo la distancia recorrida en metros
        if tipo_abierta == "dial":
            return round(g * 1000) + math.floor(h(aeropuerto) * 1000)
        return g + h(aeropuerto)

    inicial = Estado(origen, 0)
    abierta.insertar(inicial, prioridad(inicial.g, origen))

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
                abierta.insertar(hijo, prioridad(hijo.g, siguiente))

    return None, None, expandidos # se ha vaciado la abierta sin llegar al destino, no hay solucion


def fuerza_bruta(vecinos, origen, destino, tipo_abierta="monticulo"):
    # h = 0 para todos, asi la abierta se ordena solo por g (coste uniforme)
    def h_cero(aeropuerto):
        return 0
    return buscar(vecinos, origen, destino, h_cero, tipo_abierta)