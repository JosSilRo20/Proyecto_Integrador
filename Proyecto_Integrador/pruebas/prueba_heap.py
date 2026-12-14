# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:23:33 2026

@author: ANTONNY
"""


import csv
import os
import time

from estructuras.arbol_heap import HeapMaximo

# Crear Heap
heap = HeapMaximo()

# Ubicar CSV
ruta = os.path.dirname(os.path.abspath(__file__))
archivo = os.path.join(ruta, "datos", "personas.csv")

# Cargar registros
inicio = time.time()

with open(archivo, "r", encoding="utf-8") as f:

    lector = csv.reader(f)
    next(lector)

    for fila in lector:

        registro = (
            int(fila[0]),
            fila[1],
            fila[2],
            int(fila[3]),
            fila[4],
            int(fila[5])
        )

        heap.insertar(registro)

fin = time.time()

print("===== PRUEBA DEL HEAP MAXIMO =====")
print("Registros cargados:", len(heap.datos))
print("Tiempo de construccion:", round(fin - inicio, 5), "segundos")

# Obtener Top 10
inicio = time.time()

mejores = heap.obtener_top_k(10)

fin = time.time()

print("\n===== TOP 10 PUNTAJES =====")

for persona in mejores:

    print(
        "Codigo:", persona[0],
        "| Nombre:", persona[1],
        "| Puntaje:", persona[5]
    )

print("Tiempo para obtener Top 10:", round(fin - inicio, 8), "segundos")
