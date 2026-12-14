# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 15:00:52 2026

@author: ANTONNY
"""


import csv
import random
import os
import time
import tracemalloc
import gc

from motor_indexacion import MotorIndexacion

# Cantidades iniciales para probar
cantidades = [1000000]

# Datos para generar personas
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

archivo = os.path.join(carpeta, "personas.csv")


def generar_datos(cantidad):
    with open(archivo, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)

        escritor.writerow([
            "Codigo", "Nombres", "Apellidos",
            "Edad", "Ciudad", "Puntaje"
        ])

        for i in range(cantidad):
            codigo = 100001 + i
            nombre = random.choice(nombres)
            apellido = random.choice(apellidos)

            nombre_completo = nombre + " " + random.choice(nombres)
            apellido_completo = apellido + " " + random.choice(apellidos)

            edad = random.randint(18, 70)
            ciudad = random.choice(ciudades)
            puntaje = random.randint(0, 1000)

            escritor.writerow([
                codigo, nombre_completo, apellido_completo,
                edad, ciudad, puntaje
            ])


print("===== PRUEBAS DE RENDIMIENTO =====")

for cantidad in cantidades:

    print("\n================================")
    print("REGISTROS:", cantidad)
    print("================================")

    # Generar archivo CSV
    inicio = time.perf_counter()
    generar_datos(cantidad)
    fin = time.perf_counter()

    print("Tiempo de generacion:",
          round(fin - inicio, 4), "segundos")

    # Crear motor y medir memoria
    motor = MotorIndexacion()

    tracemalloc.start()

    inicio = time.perf_counter()
    motor.cargar_datos(archivo)
    fin = time.perf_counter()

    memoria_actual, memoria_maxima = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print("Tiempo de indexacion:",
          round(fin - inicio, 4), "segundos")

    print("Registros cargados:", len(motor.registros))

    print("Memoria maxima:",
          round(memoria_maxima / (1024 * 1024), 2), "MB")

    # Buscar por codigo
    codigo = 100001 + cantidad // 2

    inicio = time.perf_counter()
    motor.buscar_codigo(codigo)
    fin = time.perf_counter()

    print("Tiempo de busqueda por codigo:",
          round(fin - inicio, 6), "segundos")

    # Buscar por apellido
    inicio = time.perf_counter()
    motor.buscar_apellido("QUI")
    fin = time.perf_counter()

    print("Tiempo de busqueda por apellido:",
          round(fin - inicio, 6), "segundos")

    # Obtener los cinco mejores puntajes
    inicio = time.perf_counter()
    motor.obtener_top_k(5)
    fin = time.perf_counter()

    print("Tiempo para obtener Top 5:",
          round(fin - inicio, 6), "segundos")

    # Probar insercion
    nueva_persona = (
        9000000 + cantidad,
        "Jose Alejandro",
        "Silvera Romero",
        23,
        "Abancay",
        980
    )

    inicio = time.perf_counter()
    motor.insertar(nueva_persona)
    fin = time.perf_counter()

    print("Tiempo de insercion:",
          round(fin - inicio, 6), "segundos")

    # Probar actualizacion
    persona_actualizada = (
        9000000 + cantidad,
        "Jose Alejandro",
        "Mendoza Romero",
        24,
        "Cusco",
        990
    )

    inicio = time.perf_counter()
    motor.actualizar(9000000 + cantidad, persona_actualizada)
    fin = time.perf_counter()

    print("Tiempo de actualizacion:",
          round(fin - inicio, 6), "segundos")

    # Probar eliminacion
    inicio = time.perf_counter()
    motor.eliminar(9000000 + cantidad)
    fin = time.perf_counter()

    print("Tiempo de eliminacion:",
          round(fin - inicio, 6), "segundos")

    print("Total final de registros:", len(motor.registros))

    del motor
    gc.collect()

print("\n===== PRUEBAS FINALIZADAS =====")
