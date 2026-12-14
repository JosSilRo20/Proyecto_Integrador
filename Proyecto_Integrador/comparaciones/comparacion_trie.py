# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 15:39:39 2026

@author: ANTONNY
"""


import os
import time
from motor_indexacion import MotorIndexacion

archivo = os.path.join("datos", "personas.csv")

motor = MotorIndexacion()
motor.cargar_datos(archivo)

registros = motor.registros
prefijo = "QUI"
repeticiones = 100

print("===== COMPARACION DE BUSQUEDA POR APELLIDO =====")
print("Registros cargados:", len(registros))
print("Prefijo buscado:", prefijo)

# BUSQUEDA CON TRIE
inicio = time.perf_counter()

for i in range(repeticiones):
    resultado_trie = motor.buscar_apellido(prefijo)

tiempo_trie = (time.perf_counter() - inicio) / repeticiones

# BUSQUEDA CONVENCIONAL
inicio = time.perf_counter()

for i in range(repeticiones):
    resultado_lista = []

    for persona in registros:
        if persona[2].upper().startswith(prefijo):
            resultado_lista.append(persona)

tiempo_lista = (time.perf_counter() - inicio) / repeticiones

# COMPROBACION
suma_trie = sum(persona[0] for persona in resultado_trie)
suma_lista = sum(persona[0] for persona in resultado_lista)

print("\nRESULTADOS PROMEDIO")

print("Busqueda con Trie:",
      round(tiempo_trie, 8), "segundos")

print("Busqueda convencional:",
      round(tiempo_lista, 8), "segundos")

print("\nREGISTROS ENCONTRADOS")
print("Trie:", len(resultado_trie))
print("Convencional:", len(resultado_lista))

print("\n¿Los resultados coinciden?")
print(len(resultado_trie) == len(resultado_lista)
      and suma_trie == suma_lista)
