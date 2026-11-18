from estado import Estado
from abierta import Abierta
from cerrada import Cerrada

MINUTOS_DIA = 1440


def dias_de_espera(listo, salida):
    # los horarios se repiten cada dia, asi que si el vuelo ya ha salido cuando estoy listo cojo el del dia siguiente (o el de dentro de varios dias)
    if salida >= listo:
        return 0
    return (listo - salida + MINUTOS_DIA - 1) // MINUTOS_DIA # division entera redondeando hacia arriba


def fuerza_bruta(salidas, origen, destino, hora_inicio, holgura, holgura_al_inicio=False):
    abierta = Abierta()
    cerrada = Cerrada()
    expandidos = 0 # lo cuento para el analisis de la parte 3

    inicial = Estado(origen, hora_inicio)
    abierta.insertar(inicial, inicial.hora)

    while not abierta.esta_vacia():
        actual = abierta.extraer() # sale el que llega antes

        if cerrada.contiene(actual): # ya se llego a este aeropuerto antes, llegar mas tarde nunca es mejor porque siempre se puede esperar
            continue

        if actual.es_meta(destino):
            return actual.camino(), actual.hora, expandidos

        cerrada.insertar(actual)
        expandidos = expandidos + 1

        # la holgura es para las conexiones; en el origen ya estoy en el aeropuerto a la hora de inicio (pendiente de confirmar con el profesor)
        if actual.padre is None and not holgura_al_inicio:
            listo = actual.hora
        else:
            listo = actual.hora + holgura

        for salida, llegada, siguiente, callsign, aerolinea in salidas.get(actual.aeropuerto, []): # get porque hay aeropuertos sin vuelos de salida
            desplazamiento = dias_de_espera(listo, salida) * MINUTOS_DIA
            vuelo = (actual.aeropuerto, siguiente, salida + desplazamiento, llegada + desplazamiento, callsign, aerolinea)
            hijo = Estado(siguiente, llegada + desplazamiento, actual, vuelo)
            if not cerrada.contiene(hijo): # si a ese aeropuerto ya se llego antes no hace falta ni meterlo
                abierta.insertar(hijo, hijo.hora) # la prioridad es la hora de llegada

    return None, None, expandidos # se vacia la abierta sin llegar, no hay forma de llegar al destino