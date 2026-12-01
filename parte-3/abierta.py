class Abierta:
    # monticulo binario hecho por nosotros: siempre hay que sacar el estado de menor coste, con una lista normal habria que buscarlo entero cada vez
    # lo guardo en una lista donde los hijos de la posicion i estan en 2*i+1 y 2*i+2, y cada padre tiene menos prioridad que sus hijos, asi el menor siempre esta en la posicion 0
    def __init__(self):
        self.cola = []
        self.contador = 0 # para desempatar cuando dos estados tienen la misma prioridad, asi nunca hace falta comparar dos Estado

    def menor(self, i, j):
        # compara dos posiciones de la cola primero por prioridad y si empatan por contador, el que entro antes sale antes
        return (self.cola[i][0], self.cola[i][1]) < (self.cola[j][0], self.cola[j][1])

    def intercambiar(self, i, j):
        self.cola[i], self.cola[j] = self.cola[j], self.cola[i]

    def insertar(self, estado, prioridad):
        #la prioridad es g en fuerza bruta y g + h en A*, asi la misma abierta sirve para los dos algoritmos
        self.cola.append((prioridad, self.contador, estado))
        self.contador = self.contador + 1
        # el nuevo entra al final y lo subo mientras tenga menos prioridad que su padre, asi se mantiene el orden del monticulo
        i = len(self.cola) - 1
        while i > 0:
            padre = (i - 1) // 2
            if self.menor(i, padre):
                self.intercambiar(i, padre)
                i = padre
            else:
                break

    def extraer(self):
        # el de menor prioridad esta en la posicion 0; pongo el ultimo en su sitio y lo bajo hasta donde le toca
        self.intercambiar(0, len(self.cola) - 1)
        prioridad, contador, estado = self.cola.pop() #saco el de menor prioridad
        i = 0
        while True:
            izquierdo = 2 * i + 1
            derecho = 2 * i + 2
            menor = i
            if izquierdo < len(self.cola) and self.menor(izquierdo, menor):
                menor = izquierdo
            if derecho < len(self.cola) and self.menor(derecho, menor):
                menor = derecho
            if menor == i: #ya es menor que sus dos hijos, el monticulo esta ordenado
                break
            self.intercambiar(i, menor)
            i = menor
        return estado

    def esta_vacia(self):
        return len(self.cola) == 0

    def __len__(self):
        return len(self.cola)


class AbiertaDial:
    # algoritmo de Dial: en vez de un monticulo uso un bucket (una lista) por cada valor de prioridad, asi insertar es directo sin ordenar nada
    # las prioridades tienen que ser numeros enteros, porque cada una es la posicion de su bucket
    def __init__(self):
        self.buckets = {} # guardo los buckets en un diccionario prioridad -> lista para no reservar sitio para las prioridades que no se usan
        self.actual = None # prioridad del bucket por el que va el puntero, como la prioridad de lo que se saca nunca baja el puntero solo avanza
        self.tam = 0 # numero de estados guardados, para saber si esta vacia sin recorrer los buckets

    def insertar(self, estado, prioridad):
        if prioridad not in self.buckets:
            self.buckets[prioridad] = []
        self.buckets[prioridad].append(estado)
        self.tam = self.tam + 1
        if self.actual is None or prioridad < self.actual: #si entra algo con menos prioridad que el puntero lo muevo ahi para no saltarmelo
            self.actual = prioridad

    def extraer(self):
        while self.actual not in self.buckets: #avanzo el puntero de uno en uno hasta el primer bucket que tenga estados
            self.actual = self.actual + 1
        bucket = self.buckets[self.actual]
        estado = bucket.pop() #todos los del bucket tienen la misma prioridad, asi que da igual cual saco
        if not bucket: #si el bucket se queda vacio lo borro para que el puntero no se pare en el la proxima vez
            del self.buckets[self.actual]
        self.tam = self.tam - 1
        return estado

    def esta_vacia(self):
        return self.tam == 0

    def __len__(self):
        return self.tam