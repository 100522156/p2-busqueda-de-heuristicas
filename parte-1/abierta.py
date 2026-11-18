import heapq


class Abierta:
    # uso un cola (heapq) porque siempre hay que sacar el estado de menor coste, con una lista normal habria que buscarlo entero cada vez
    def __init__(self):
        self.cola = []
        self.contador = 0 # para desempatar cuando dos estados tienen la misma prioridad, asi heapq no intenta comparar dos Estado

    def insertar(self, estado, prioridad):
        #la prioridad es g en fuerza bruta y g + h en A*, asi la misma abierta sirve para los dos algoritmos
        heapq.heappush(self.cola, (prioridad, self.contador, estado))
        self.contador = self.contador + 1

    def extraer(self):
        prioridad, contador, estado = heapq.heappop(self.cola) #saca el de menor prioridad
        return estado

    def esta_vacia(self):
        return len(self.cola) == 0

    def __len__(self):
        return len(self.cola)