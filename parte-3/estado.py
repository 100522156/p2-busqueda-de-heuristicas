class Estado:
    # un estado es estar en un aeropuerto a una hora concreta (en minutos desde el 1 de diciembre a las 00:00)
    def __init__(self, aeropuerto, hora, padre=None, vuelo=None):
        self.aeropuerto = aeropuerto
        self.hora = hora # hora de llegada al aeropuerto, es lo que queremos minimizar porque el tiempo de viaje cuenta desde la hora de inicio de la entrada
        self.padre = padre # el estado anterior para reconstruir la ruta
        self.vuelo = vuelo # el vuelo con el que se ha llegado aqui (origen, destino, salida, llegada, callsign, aerolinea), hace falta para escribir la solucion

    def es_meta(self, destino):
        return self.aeropuerto == destino

    def camino(self):
        #igual que en la parte 1 pero guardo los vuelos en vez de los aeropuertos, porque la salida pide una linea por vuelo
        vuelos = []
        actual = self
        while actual.padre is not None: # el estado inicial no tiene vuelo, por eso paro antes de llegar a el
            vuelos.append(actual.vuelo)
            actual = actual.padre
        vuelos.reverse()
        return vuelos