# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 15:14:59 2026

@author: joses
"""


import time
import random
import gc
from estructuras.arbol_avl import ArbolAVL


def probar_insercion(cantidad):

    registros = []

    for i in range(cantidad):
        codigo = 100001 + i

        registro = (
            codigo,
            "Jose",
            "Quispe",
            23,
            "Abancay",
            500
        )

        registros.append(registro)

    print("\nREGISTROS:", cantidad)

    # 1. INSERCION ASCENDENTE
    arbol = ArbolAVL()
    raiz = None

    inicio = time.perf_counter()

    for registro in registros:
        raiz = arbol.insertar(raiz, registro)

    tiempo_ascendente = time.perf_counter() - inicio
    equilibrio_ascendente = arbol.verificar_equilibrio(raiz)

    print("\nInsercion ascendente:",
          round(tiempo_ascendente, 6), "segundos")
    print("Arbol equilibrado:", equilibrio_ascendente)

    del arbol, raiz
    gc.collect()

    # 2. INSERCION DESCENDENTE
    arbol = ArbolAVL()
    raiz = None

    inicio = time.perf_counter()

    for registro in reversed(registros):
        raiz = arbol.insertar(raiz, registro)

    tiempo_descendente = time.perf_counter() - inicio
    equilibrio_descendente = arbol.verificar_equilibrio(raiz)

    print("\nInsercion descendente:",
          round(tiempo_descendente, 6), "segundos")
    print("Arbol equilibrado:", equilibrio_descendente)

    del arbol, raiz
    gc.collect()

    # 3. INSERCION ALEATORIA
    aleatorios = registros.copy()
    random.Random(42).shuffle(aleatorios)

    arbol = ArbolAVL()
    raiz = None

    inicio = time.perf_counter()

    for registro in aleatorios:
        raiz = arbol.insertar(raiz, registro)

    tiempo_aleatorio = time.perf_counter() - inicio
    equilibrio_aleatorio = arbol.verificar_equilibrio(raiz)

    print("\nInsercion aleatoria:",
          round(tiempo_aleatorio, 6), "segundos")
    print("Arbol equilibrado:", equilibrio_aleatorio)

    del arbol, raiz, aleatorios, registros
    gc.collect()


if __name__ == "__main__":

    cantidades = [1000, 10000, 100000, 500000, 1000000]

    print("===== PRUEBAS DE ORDEN DE INSERCION AVL =====")

    for cantidad in cantidades:
        probar_insercion(cantidad)

    print("\n===== PRUEBAS FINALIZADAS =====")
