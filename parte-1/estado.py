class Estado:
    # un estado es estar en un aeropuerto habiendo recorrido g km desde el origen
    def __init__(self, aeropuerto, g, padre=None):
        self.aeropuerto = aeropuerto
        self.g = g #km acumulados desde el origen, es el coste que queremos minimizar(coste acumulado g)
        self.padre = padre # guardo el estado anterior para poder reconstruir la ruta al llegar al destino

    def es_meta(self, destino):
        return self.aeropuerto == destino

    def camino(self):
        #voy subiendo por los padres desde el destino hasta el origen y luego le doy la vuelta
        ruta = []
        actual = self
        while actual is not None:
            ruta.append(actual.aeropuerto)
            actual = actual.padre
        ruta.reverse()
        return ruta