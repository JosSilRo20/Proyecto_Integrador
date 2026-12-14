# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 15:29:15 2026

@author: ANTONNY
"""


import csv
import random
import os
import time
from motor_indexacion import MotorIndexacion


def generar_datos(cantidad):

    archivo = os.path.join("datos", "personas.csv")

    nombres = ["Jose", "Carlos", "Maria", "Ana", "Pedro"]
    apellidos = ["Quispe", "Mendoza", "Romero", "Flores", "Huaman"]
    ciudades = ["Abancay", "Cusco", "Andahuaylas", "Lima"]

    with open(archivo, "w", newline="", encoding="utf-8") as f:

        escritor = csv.writer(f)
        escritor.writerow([
            "Codigo", "Nombres", "Apellidos",
            "Edad", "Ciudad", "Puntaje"
        ])

        for i in range(cantidad):

            escritor.writerow([
                100001 + i,
                random.choice(nombres),
                random.choice(apellidos),
                random.randint(18, 70),
                random.choice(ciudades),
                random.randint(0, 1000)
            ])

    return archivo


def medir_operaciones(cantidad):

    archivo = generar_datos(cantidad)

    motor = MotorIndexacion()
    motor.cargar_datos(archivo)

    print("\nREGISTROS:", cantidad)
    print("Registros cargados:", len(motor.registros))

    nuevo = (
        2000000, "Jose Alejandro", "Silvera Romero",
        23, "Abancay", 980
    )

    # INSERTAR
    inicio = time.perf_counter()
    motor.insertar(nuevo)
    tiempo_insertar = time.perf_counter() - inicio

    actualizado = (
        2000000, "Jose Alejandro", "Silvera Romero",
        24, "Cusco", 990
    )

    # ACTUALIZAR
    inicio = time.perf_counter()
    motor.actualizar(2000000, actualizado)
    tiempo_actualizar = time.perf_counter() - inicio

    # ELIMINAR
    inicio = time.perf_counter()
    motor.eliminar(2000000)
    tiempo_eliminar = time.perf_counter() - inicio

    print("Tiempo de insercion:",
          round(tiempo_insertar, 6), "segundos")

    print("Tiempo de actualizacion:",
          round(tiempo_actualizar, 6), "segundos")

    print("Tiempo de eliminacion:",
          round(tiempo_eliminar, 6), "segundos")

    print("Registros finales:", len(motor.registros))


if __name__ == "__main__":

    cantidades = [1000, 10000, 100000, 500000, 1000000]

    for cantidad in cantidades:
        medir_operaciones(cantidad)
