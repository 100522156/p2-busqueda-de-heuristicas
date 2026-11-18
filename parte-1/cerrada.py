class Cerrada:
    # uso un set porque solo necesito saber si un aeropuerto ya se ha expandido, y comprobarlo en un set es inmediato, en una lista habria que recorrerla entera
    def __init__(self):
        self.visitados = set()

    def insertar(self, estado):
        self.visitados.add(estado.aeropuerto) # guardo solo el aeropuerto porque dos estados en el mismo aeropuerto son el mismo estado aunque vengan por caminos distintos

    def contiene(self, estado):
        return estado.aeropuerto in self.visitados

    def __len__(self):
        return len(self.visitados)