# Practica 2 - Busqueda 

## Requisitos
- Python 3.12, sin librerías externas.
- `vertices.csv` y `edges.csv` en el directorio desde el que se ejecuta el script
  (o en la misma carpeta que el script).

## Parte 1: distancia mínima
    cd parte-1
    ./sol-1.py ejemplos/ejemplo-1.in salida.dat

Entrada: aeropuerto de salida y de destino (una linea cada uno).
 
Hay dos algoritmos implementados en algoritmo.py para elegir, los dos se encuentran en la ruta optima
fuerza bruta es con coste uniforme sin hueristica h=0
a_estrella que si tiene heuristica y es la distancia haversine(la distancia en linea recta hasta el destino)

El algoritmo se elige con ALGORITMO en sol-1.py de esta forma:
ALGORITMO = "a_estrella" #que esta por defecto
ALGORITMO = "fuerza_bruta"


## Parte 2: tiempo de viaje mínimo
    cd parte-2
    ./sol-2.py ejemplos/ejemplo-1.in salida.dat

Entrada: aeropuerto de salida, aeropuerto de destino, hora de inicio (HH:MM) y holgura en minutos (una línea cada uno).

## Estadísticas
Los scripts muestran tambien los nodos expandidos y el tiempo de búsqueda, que usamos para el analisis de la memoria. Se escriben por `stderr`, asi que se ven en la terminal pero no forman parte de la salida estandar ni del fichero de salida.