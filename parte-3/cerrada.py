class Cerrada:
    # uso un set porque solo necesito saber si un aeropuerto ya se ha expandido, y comprobarlo en un set es inmediato, en una lista habria que recorrerla entera
    def __init__(self):
        self.visitados = set()

    def insertar(self, estado):
        # guardo solo el aeropuerto: si ya se expandio llegando antes, llegar mas tarde nunca es mejor porque siempre se puede esperar en el aeropuerto
        self.visitados.add(estado.aeropuerto)

    def contiene(self, estado):
        return estado.aeropuerto in self.visitados

    def __len__(self):
        return len(self.visitados)