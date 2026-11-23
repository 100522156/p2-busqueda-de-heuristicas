class Cerrada:
    # para cada aeropuerto guardo los estados ya expandidos como (hora de llegada, salida del primer vuelo), en un diccionario para encontrar los de un aeropuerto al instante
    def __init__(self):
        self.visitados = {}
        self.total = 0

    def insertar(self, estado):
        if estado.aeropuerto not in self.visitados:
            self.visitados[estado.aeropuerto] = []
        self.visitados[estado.aeropuerto].append((estado.hora, estado.inicio))
        self.total = self.total + 1

    def contiene(self, estado):
        # un estado sobra si ya se expandio otro en el mismo aeropuerto que llego antes o a la vez y salio despues o a la vez:
        # desde ese se pueden coger los mismos vuelos y el viaje dura lo mismo o menos, asi que este nunca puede dar algo mejor
        for hora, inicio in self.visitados.get(estado.aeropuerto, []):
            if inicio is None or estado.inicio is None: # el estado inicial solo se compara consigo mismo
                if inicio is None and estado.inicio is None:
                    return True
            elif hora <= estado.hora and inicio >= estado.inicio:
                return True
        return False

    def __len__(self):
        return self.total