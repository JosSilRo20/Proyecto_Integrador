# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 15:35:02 2026

@author: ANTONNY
"""


import os
import time
from motor_indexacion import MotorIndexacion


# Cargar los datos
archivo = os.path.join("datos", "personas.csv")

motor = MotorIndexacion()
motor.cargar_datos(archivo)

registros = motor.registros

print("===== COMPARACION DE BUSQUEDA POR CODIGO =====")
print("Registros cargados:", len(registros))


# Código que vamos a buscar
codigo_buscar = registros[-1][0]


# BUSQUEDA CON AVL
inicio = time.perf_counter()

for i in range(1000):
    resultado_avl = motor.buscar_codigo(codigo_buscar)

tiempo_avl = (time.perf_counter() - inicio) / 1000


# BUSQUEDA SECUENCIAL
inicio = time.perf_counter()

for i in range(1000):
    resultado_lista = None

    for persona in registros:
        if persona[0] == codigo_buscar:
            resultado_lista = persona
            break

tiempo_lista = (time.perf_counter() - inicio) / 1000


# RESULTADOS
print("\nRESULTADOS PROMEDIO")

print("Busqueda con AVL:",
      round(tiempo_avl, 8), "segundos")

print("Busqueda secuencial:",
      round(tiempo_lista, 8), "segundos")

print("\nRESULTADO ENCONTRADO:")
print(resultado_avl.registro)

print("\n¿Ambos metodos encontraron el mismo registro?")
print(resultado_avl.registro == resultado_lista)
