from estado import Estado
from abierta import Abierta
from cerrada import Cerrada

MINUTOS_DIA = 1440 # lo uso para pasar al dia siguiente, los horarios se repiten cada 24h


def dias_de_espera(listo, salida):
    # los horarios se repiten cada dia, asi que si el vuelo ya ha salido cuando estoy listo cojo el del dia siguiente (o el de dentro de varios dias)
    if salida >= listo: #si el vuelo sale despues de estar listo lo cojo ese mismo dia
        return 0
    return (listo - salida + MINUTOS_DIA - 1) // MINUTOS_DIA # division entera redondeando hacia arriba para saber cuantos dias hay que esperar


def fuerza_bruta(salidas, origen, destino, hora_inicio, holgura):
    abierta = Abierta()
    cerrada = Cerrada()
    expandidos = 0 # lo cuento para el analisis de la parte 3

    inicial = Estado(origen, hora_inicio) #el estado inicial no tiene padre, ni vuelo, ni inicio porque todavia no se ha cogido ningun vuelo
    abierta.insertar(inicial, (0, inicial.hora)) #la prioridad es (duracion, hora de llegada), al principio la duracion es 0

    while not abierta.esta_vacia():
        actual = abierta.extraer() # saco el que menos tiempo lleva viajando

        if cerrada.contiene(actual): #si ya hay otro mejor o igual en ese aeropuerto lo descarto, ver contiene en cerrada.py
            continue

        # compruebo la meta al sacar y no al generar, si no podria devolver un viaje que no es el mas corto
        if actual.es_meta(destino):
            return actual.camino(), actual.duracion(), expandidos

        cerrada.insertar(actual) #lo apunto como expandido para no volver a expandir nada peor en ese aeropuerto
        expandidos = expandidos + 1

        # la holgura es para las conexiones; antes del primer vuelo no hace falta porque el tiempo empieza a contar en su salida
        if actual.padre is None:
            listo = actual.hora
        else:
            listo = actual.hora + holgura

        for salida, llegada, siguiente, callsign, aerolinea in salidas.get(actual.aeropuerto, []): # get porque hay aeropuertos sin vuelos de salida
            desplazamiento = dias_de_espera(listo, salida) * MINUTOS_DIA #minutos que hay que sumar si el vuelo es de otro dia
            salida = salida + desplazamiento
            llegada = llegada + desplazamiento
            inicio = actual.inicio #el hijo hereda la salida del primer vuelo de su padre
            if inicio is None: # este es el primer vuelo del viaje, el tiempo empieza a contar en su salida
                inicio = salida
            vuelo = (actual.aeropuerto, siguiente, salida, llegada, callsign, aerolinea) #lo guardo en el estado para poder escribir la solucion al final
            hijo = Estado(siguiente, llegada, actual, vuelo, inicio)
            if not cerrada.contiene(hijo): #si ya esta dominado no hace falta ni meterlo en la abierta
                # la prioridad es la duracion; si dos empatan sale antes el que llega antes, asi el resultado no depende del orden del csv
                abierta.insertar(hijo, (hijo.duracion(), hijo.hora))

    return None, None, expandidos # se vacia la abierta sin llegar, no hay forma de llegar al destino