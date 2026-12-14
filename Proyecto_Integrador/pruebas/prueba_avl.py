# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 14:56:19 2026

@author: ANTONNY
"""

import csv
import os
import time

from estructuras.arbol_avl import ArbolAVL

# Crear el árbol
arbol = ArbolAVL()
raiz = None

# Ubicar el archivo CSV
ruta = os.path.dirname(os.path.abspath(__file__))
archivo = os.path.join(ruta, "datos", "personas.csv")

# Leer e insertar los registros
inicio = time.time()

with open(archivo, "r", encoding="utf-8") as f:

    lector = csv.reader(f)
    next(lector)  # Saltar encabezados

    for fila in lector:

        registro = (
            int(fila[0]),
            fila[1],
            fila[2],
            int(fila[3]),
            fila[4],
            int(fila[5])
        )

        raiz = arbol.insertar(raiz, registro)

fin = time.time()

print("===== PRUEBA DEL ARBOL AVL =====")
print("Registros cargados:", sum(1 for _ in arbol.recorrer_inorden(raiz)))
print("Tiempo de construccion:", round(fin - inicio, 5), "segundos")

# Buscar una persona
codigo_buscar = 100500

inicio = time.time()
resultado = arbol.buscar(raiz, codigo_buscar)
fin = time.time()

if resultado is not None:
    print("\nPersona encontrada:")
    print("Codigo:", resultado.registro[0])
    print("Nombres:", resultado.registro[1])
    print("Apellidos:", resultado.registro[2])
    print("Edad:", resultado.registro[3])
    print("Ciudad:", resultado.registro[4])
    print("Puntaje:", resultado.registro[5])
else:
    print("Persona no encontrada")

print("Tiempo de busqueda:", round(fin - inicio, 8), "segundos")

# Mostrar los primeros 5 registros ordenados
print("\nPrimeros 5 codigos ordenados:")

for i, registro in enumerate(arbol.recorrer_inorden(raiz)):
    if i == 5:
        break
    print(registro[0])


# Busqueda por intervalo
print("\nBUSQUEDA POR INTERVALO")

resultados = arbol.buscar_intervalo(raiz, 100100, 100200)

print("Personas encontradas:", len(resultados))

for persona in resultados[:5]:
    print(persona)
    
    
# Orden ascendente
print("\nCODIGOS EN ORDEN ASCENDENTE")

for i, registro in enumerate(arbol.recorrer_inorden(raiz)):
    if i == 10:
        break
    print(registro[0])

#for registro in arbol.recorrer_inorden(raiz):
#    print(registro[0])
    

# Orden descendente
print("\nCODIGOS EN ORDEN DESCENDENTE")

for i, registro in enumerate(arbol.recorrer_descendente(raiz)):
    if i == 10:
        break
    print(registro[0])
    
#for registro in arbol.recorrer_descendente(raiz):
#    print(registro[0])
    
    
    
# INSERTAR UNA NUEVA PERSONA

nueva_persona = (
    101001,
    "Jose Alejandro",
    "Silvera Romero",
    22,
    "Andahuaylas",
    950
)

inicio = time.time()

raiz = arbol.insertar(raiz, nueva_persona)

fin = time.time()

print("\n===== NUEVO REGISTRO INSERTADO =====")
print("Codigo:", nueva_persona[0])
print("Nombres:", nueva_persona[1])
print("Apellidos:", nueva_persona[2])
print("Tiempo de insercion:", round(fin - inicio, 8), "segundos")


# COMPROBAR LA INSERCION

resultado = arbol.buscar(raiz, 101001)

if resultado is not None:
    print("\nRegistro encontrado correctamente:")
    print(resultado.registro)
else:
    print("\nNo se encontro el registro")
    
    

# ACTUALIZAR UNA PERSONA

persona_actualizada = (
    101001,
    "Jose Alejandro",
    "Silvera Romero",
    23,
    "Cusco",
    980
)

resultado = arbol.actualizar(
    raiz, 101001, persona_actualizada
)

if resultado:
    print("\n===== PERSONA ACTUALIZADA =====")
    print(arbol.buscar(raiz, 101001).registro)
else:
    print("\nPersona no encontrada")
    
    

# ELIMINAR UNA PERSONA

codigo_eliminar = 101001

raiz = arbol.eliminar(raiz, codigo_eliminar)

print("\n===== ELIMINACION DE PERSONA =====")

resultado = arbol.buscar(raiz, codigo_eliminar)

if resultado is None:
    print("Persona eliminada correctamente", codigo_eliminar)
else:
    print("No se pudo eliminar")
    
    
    
# VERIFICAR EQUILIBRIO DEL AVL

print("\n===== VERIFICACION DEL ARBOL AVL =====")

if arbol.verificar_equilibrio(raiz):
    print("El arbol AVL esta equilibrado correctamente")
else:
    print("El arbol AVL no esta equilibrado")




