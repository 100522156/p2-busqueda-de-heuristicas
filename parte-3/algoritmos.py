from estado import Estado
from abierta import Abierta, AbiertaDial
from cerrada import Cerrada

MINUTOS_DIA = 1440 # lo uso para pasar al dia siguiente, los horarios se repiten cada 24h


def dias_de_espera(listo, salida):
    # los horarios se repiten cada dia, asi que si el vuelo ya ha salido cuando estoy listo cojo el del dia siguiente (o el de dentro de varios dias)
    if salida >= listo: #si el vuelo sale despues de estar listo lo cojo ese mismo dia
        return 0
    return (listo - salida + MINUTOS_DIA - 1) // MINUTOS_DIA # division entera redondeando hacia arriba para saber cuantos dias hay que esperar


def fuerza_bruta(salidas, origen, destino, hora_inicio, holgura, tipo_abierta="monticulo"):
    # elijo la estructura de la lista abierta, las dos tienen los mismos metodos asi que el resto de la busqueda no cambia
    # aqui dial no necesita ningun cambio porque la prioridad ya es un entero (la hora en minutos)
    if tipo_abierta == "dial":
        abierta = AbiertaDial()
    else:
        abierta = Abierta()
    cerrada = Cerrada()
    expandidos = 0 # lo cuento para el analisis de la parte 3

    inicial = Estado(origen, hora_inicio) #el estado inicial no tiene padre ni vuelo, se esta en el origen a la hora de inicio
    abierta.insertar(inicial, inicial.hora) #la prioridad es la hora de llegada

    while not abierta.esta_vacia():
        actual = abierta.extraer() # saco el que llega antes

        if cerrada.contiene(actual): #ya se llego antes a este aeropuerto, este estado no puede dar nada mejor
            continue

        # compruebo la meta al sacar y no al generar, si no podria devolver un viaje que no es el mas corto
        if actual.es_meta(destino):
            # el tiempo de viaje cuenta desde la hora de inicio de la entrada, asi que lo que se espera en el origen tambien cuenta
            return actual.camino(), actual.hora - hora_inicio, expandidos

        cerrada.insertar(actual) #lo apunto como expandido para no volver a expandir este aeropuerto
        expandidos = expandidos + 1

        # la holgura es para las conexiones; en el origen ya estoy en el aeropuerto a la hora de inicio
        if actual.padre is None:
            listo = actual.hora
        else:
            listo = actual.hora + holgura

        for salida, llegada, siguiente, callsign, aerolinea in salidas.get(actual.aeropuerto, []): # get porque hay aeropuertos sin vuelos de salida
            desplazamiento = dias_de_espera(listo, salida) * MINUTOS_DIA #minutos que hay que sumar si el vuelo es de otro dia
            salida = salida + desplazamiento
            llegada = llegada + desplazamiento
            vuelo = (actual.aeropuerto, siguiente, salida, llegada, callsign, aerolinea) #lo guardo en el estado para poder escribir la solucion al final
            hijo = Estado(siguiente, llegada, actual, vuelo)
            if not cerrada.contiene(hijo): #si a ese aeropuerto ya se llego antes no hace falta ni meterlo en la abierta
                abierta.insertar(hijo, hijo.hora)

    return None, None, expandidos # se vacia la abierta sin llegar, no hay forma de llegar al destino