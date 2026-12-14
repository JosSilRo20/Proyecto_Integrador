# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 15:09:30 2026

@author: ANTONNY
"""


import csv
import random
import os
import time
import gc
import tracemalloc

from motor_indexacion import MotorIndexacion

cantidades = [1000, 10000, 100000, 500000, 1000000]
repeticiones = 5

nombres = [
    "Juan", "Maria", "Pedro", "Ana", "Jose",
    "Luis", "Carlos", "Lucia", "Rosa", "Miguel"
]

apellidos = [
    "Garcia", "Quispe", "Mendoza", "Lopez",
    "Torres", "Rojas", "Flores", "Sanchez",
    "Perez", "Huaman"
]

ciudades = [
    "Cusco", "Lima", "Andahuaylas",
    "Abancay", "Arequipa", "Ayacucho"
]

ruta = os.path.dirname(os.path.abspath(__file__))
carpeta = os.path.join(ruta, "datos")
os.makedirs(carpeta, exist_ok=True)

archivo = os.path.join(carpeta, "pruebas_promedio.csv")


def generar_datos(cantidad):

    with open(archivo, "w", newline="", encoding="utf-8") as f:

        escritor = csv.writer(f)

        escritor.writerow([
            "Codigo", "Nombres", "Apellidos",
            "Edad", "Ciudad", "Puntaje"
        ])

        for i in range(cantidad):

            nombre = random.choice(nombres)
            apellido = random.choice(apellidos)

            escritor.writerow([
                100001 + i,
                nombre + " " + random.choice(nombres),
                apellido + " " + random.choice(apellidos),
                random.randint(18, 70),
                random.choice(ciudades),
                random.randint(0, 1000)
            ])


print("===== PRUEBAS CON PROMEDIOS =====")

for cantidad in cantidades:

    print("\nREGISTROS:", cantidad)

    tiempos_carga = []
    memorias = []

    # Repetir cinco veces la generación e indexación
    for repeticion in range(repeticiones):

        generar_datos(cantidad)

        motor = MotorIndexacion()

        tracemalloc.start()

        inicio = time.perf_counter()
        motor.cargar_datos(archivo)
        fin = time.perf_counter()

        actual, maxima = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        tiempos_carga.append(fin - inicio)
        memorias.append(maxima / (1024 * 1024))

        print("Repeticion", repeticion + 1,
              "- Registros:", len(motor.registros))

        del motor
        gc.collect()

    promedio_carga = sum(tiempos_carga) / repeticiones
    promedio_memoria = sum(memorias) / repeticiones

    # Generar nuevamente los datos para medir búsquedas
    generar_datos(cantidad)

    motor = MotorIndexacion()
    motor.cargar_datos(archivo)

        # BUSQUEDA DE CODIGO EXISTENTE

    codigo = 100001 + cantidad // 2

    inicio = time.perf_counter()

    for i in range(1000):
        motor.buscar_codigo(codigo)

    tiempo_codigo = (time.perf_counter() - inicio) / 1000

    comparaciones_existente = motor.avl.comparaciones
    nodos_existente = motor.avl.nodos_visitados

    # BUSQUEDA DE CODIGO INEXISTENTE

    codigo_inexistente = 99999

    inicio = time.perf_counter()

    for i in range(1000):
        motor.buscar_codigo(codigo_inexistente)

    tiempo_inexistente = (time.perf_counter() - inicio) / 1000

    comparaciones_inexistente = motor.avl.comparaciones
    nodos_inexistente = motor.avl.nodos_visitados

    inicio = time.perf_counter()

    for i in range(100):
        motor.buscar_apellido("QUI")

    tiempo_apellido = (time.perf_counter() - inicio) / 100

    inicio = time.perf_counter()

    for i in range(100):
        motor.obtener_top_k(5)

    tiempo_top = (time.perf_counter() - inicio) / 100

    print("\nRESULTADOS PROMEDIO")
    print("Indexacion:", round(promedio_carga, 6), "segundos")
    print("Memoria:", round(promedio_memoria, 2), "MB")
    print("\\n===== BUSQUEDA EXISTENTE =====")

    print("Tiempo promedio:",
          round(tiempo_codigo, 8), "segundos")

    print("Comparaciones:", comparaciones_existente)

    print("Nodos visitados:", nodos_existente)

    print("\\n===== BUSQUEDA INEXISTENTE =====")

    print("Tiempo promedio:",
          round(tiempo_inexistente, 8), "segundos")

    print("Comparaciones:", comparaciones_inexistente)

    print("Nodos visitados:", nodos_inexistente)
    print("Busqueda por apellido:", round(tiempo_apellido, 8), "segundos")
    print("Top 5:", round(tiempo_top, 8), "segundos")

    print("Tiempo de lectura CSV:", motor.tiempo_lectura)
    print("Tiempo de construccion AVL:", motor.tiempo_avl)
    print("Tiempo de construccion Trie:", motor.tiempo_trie)
    print("Tiempo de construccion Heap:", motor.tiempo_heap)

    del motor
    gc.collect()

print("\n===== PRUEBAS FINALIZADAS =====")

