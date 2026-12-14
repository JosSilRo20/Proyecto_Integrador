# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 15:40:58 2026

@author: ANTONNY
"""


import os
import time
from motor_indexacion import MotorIndexacion

# ALGORITMO MERGE SORT
def merge_sort_puntaje(registros):

    # Caso base
    if len(registros) <= 1:
        return registros

    # Dividir los registros en dos partes
    mitad = len(registros) // 2

    izquierda = merge_sort_puntaje(registros[:mitad])
    derecha = merge_sort_puntaje(registros[mitad:])

    resultado = []

    i = 0
    j = 0

    # Comparar los puntajes de ambas partes
    while i < len(izquierda) and j < len(derecha):

        if izquierda[i][5] >= derecha[j][5]:
            resultado.append(izquierda[i])
            i += 1

        else:
            resultado.append(derecha[j])
            j += 1

    # Agregar los elementos restantes
    while i < len(izquierda):
        resultado.append(izquierda[i])
        i += 1

    while j < len(derecha):
        resultado.append(derecha[j])
        j += 1

    return resultado

archivo = os.path.join("datos", "personas.csv")

motor = MotorIndexacion()
motor.cargar_datos(archivo)

registros = motor.registros

repeticiones = 100

print("===== COMPARACION DE TOP 5 =====")
print("Registros cargados:", len(registros))

# BUSQUEDA CON HEAP
inicio = time.perf_counter()

for i in range(repeticiones):
    resultado_heap = motor.obtener_top_k(5)

tiempo_heap = (time.perf_counter() - inicio) / repeticiones

# METODO CONVENCIONAL
inicio = time.perf_counter()

for i in range(repeticiones):
    copia = registros.copy()
    copia.sort(key=lambda persona: persona[5], reverse=True)
    resultado_lista = copia[:5]

tiempo_lista = (time.perf_counter() - inicio) / repeticiones

# COMPROBACION
puntajes_heap = [persona[5] for persona in resultado_heap]
puntajes_lista = [persona[5] for persona in resultado_lista]

print("\nRESULTADOS PROMEDIO")

print("Heap:", round(tiempo_heap, 8), "segundos")
print("Ordenamiento convencional:",
      round(tiempo_lista, 8), "segundos")

print("\nTOP 5 CON HEAP")
for persona in resultado_heap:
    print(persona)

print("\nTOP 5 CONVENCIONAL")
for persona in resultado_lista:
    print(persona)

print("\n¿Los puntajes están ordenados correctamente?")
print(puntajes_heap == puntajes_lista)

print("\n¿Ambos métodos obtuvieron el mismo puntaje mínimo del Top 5?")
print(min(puntajes_heap) == min(puntajes_lista))
