# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 16:00:10 2026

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


cantidades = [1000, 10000, 100000, 500000, 1000000]

print("===== PRUEBAS DE INTERVALO Y ORDENAMIENTO =====")

for cantidad in cantidades:

    archivo = generar_datos(cantidad)

    motor = MotorIndexacion()
    motor.cargar_datos(archivo)

    # BUSQUEDA POR INTERVALO
    minimo = 100001 + cantidad // 2
    maximo = minimo + 99

    inicio = time.perf_counter()
    resultado_intervalo = motor.buscar_intervalo(minimo, maximo)
    tiempo_intervalo = time.perf_counter() - inicio

    # RECUPERACION ASCENDENTE
    inicio = time.perf_counter()
    ascendente = list(motor.obtener_ascendente())
    tiempo_ascendente = time.perf_counter() - inicio

    # RECUPERACION DESCENDENTE
    inicio = time.perf_counter()
    descendente = list(motor.obtener_descendente())
    tiempo_descendente = time.perf_counter() - inicio

    print("\nREGISTROS:", cantidad)

    print("Busqueda por intervalo:",
          round(tiempo_intervalo, 6), "segundos")

    print("Registros encontrados:",
          len(resultado_intervalo))

    print("Recuperacion ascendente:",
          round(tiempo_ascendente, 6), "segundos")

    print("Recuperacion descendente:",
          round(tiempo_descendente, 6), "segundos")

    print("Cantidad ascendente:", len(ascendente))
    print("Cantidad descendente:", len(descendente))

    correcto_ascendente = all(
    ascendente[i][0] < ascendente[i + 1][0]
    for i in range(len(ascendente) - 1)
)

correcto_descendente = all(
    descendente[i][0] > descendente[i + 1][0]
    for i in range(len(descendente) - 1)
)

print("¿Orden ascendente correcto?", correcto_ascendente)
print("¿Orden descendente correcto?", correcto_descendente)

print("\n===== PRUEBAS FINALIZADAS =====")
