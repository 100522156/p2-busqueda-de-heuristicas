# Practica 2 - Busqueda

## Requisitos
- Python 3.12, sin librerias externas.
- `vertices.csv` y `edges.csv` en el directorio desde el que se ejecuta el script
  (o en la misma carpeta que el script).

## Parte 1: distancia minima con fuerza bruta
    cd parte-1
    ./sol-1.py ejemplos/ejemplo-1.in salida.dat

Entrada: aeropuerto de salida y de destino (una linea cada uno).

Usa busqueda de coste uniforme (fuerza bruta, h = 0): expande los aeropuertos
por orden de distancia recorrida.

## Parte 2: distancia minima con busqueda heuristica
    cd parte-2
    ./sol-2.py ejemplos/ejemplo-1.in salida.dat

Misma entrada y salida que la Parte 1.

Usa A* con la distancia haversine (la distancia en linea recta hasta el destino)
como heuristica. Encuentra la misma ruta optima que la Parte 1, expandiendo
menos nodos.

## Parte 3: tiempo de viaje minimo
    cd parte-3
    ./sol-3.py ejemplos/ejemplo-1.in salida.dat

Entrada: aeropuerto de salida, aeropuerto de destino, hora de inicio (HH:MM)
y holgura en minutos (una linea cada uno).

Usa busqueda de coste uniforme sobre los horarios de los vuelos. El tiempo de
viaje se cuenta desde la hora de inicio y la holgura se aplica en cada conexion.

## Estadisticas
Los scripts muestran tambien los nodos expandidos y el tiempo de busqueda, que
usamos para el analisis de la memoria. Se escriben por `stderr`, asi que se ven
en la terminal pero no forman parte de la salida estandar ni del fichero de salida.