class Estado:
    # un estado es estar en un aeropuerto a una hora concreta habiendo salido del origen con un primer vuelo concreto
    def __init__(self, aeropuerto, hora, padre=None, vuelo=None, inicio=None):
        self.aeropuerto = aeropuerto
        self.hora = hora # hora de llegada al aeropuerto (en minutos desde el 1 de diciembre a las 00:00)
        self.inicio = inicio # hora de salida del primer vuelo, el tiempo de viaje se cuenta desde aqui; es None mientras no se ha cogido ningun vuelo
        self.padre = padre # el estado anterior para reconstruir la ruta
        self.vuelo = vuelo # el vuelo con el que se ha llegado aqui (origen, destino, salida, llegada, callsign, aerolinea), hace falta para escribir la solucion

    def duracion(self):
        # es el coste que queremos minimizar: desde la salida del primer vuelo hasta la llegada aqui
        if self.inicio is None:
            return 0
        return self.hora - self.inicio

    def clave(self):
        # dos estados son el mismo si estan en el mismo aeropuerto y salieron con el mismo primer vuelo; con el mismo primer vuelo llegar antes siempre es mejor,
        # pero con primeros vuelos distintos no, porque uno puede llegar antes y llevar mas tiempo viajando
        return (self.aeropuerto, self.inicio)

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