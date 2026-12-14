# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:57:56 2026

@author: ANTONNY
"""

import csv
import os
import time

from estructuras.arbol_trie import Trie

# Crear el Trie
trie = Trie()

# Ubicar archivo CSV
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

        trie.insertar(fila[2], registro)

fin = time.time()

print("===== PRUEBA DEL TRIE =====")
print("Tiempo de construccion:", round(fin - inicio, 5), "segundos")

# PROBAR DIFERENTES PREFIJOS

prefijos = ["QUI", "RO", "ME", "VA", "LO"]

for prefijo in prefijos:

    inicio = time.time()

    resultados = trie.buscar_prefijo(prefijo)

    fin = time.time()

    print("\nPrefijo:", prefijo)
    print("Personas encontradas:", len(resultados))

    for persona in resultados[:10]:
        print(persona)
    print("Tiempo:", round(fin - inicio, 8), "segundos")
    
    
# PROBAR ELIMINACION

print("\n===== ELIMINAR PERSONA DEL TRIE =====")

resultados = trie.buscar_prefijo("QUI")

if len(resultados) > 0:

    persona = resultados[0]

    eliminado = trie.eliminar(
        persona[2],
        persona[0]
    )

    if eliminado:
        print("Persona eliminada correctamente")
        print("Codigo eliminado:", persona[0])
        print("Apellido:", persona[2])

else:
    print("No hay personas para eliminar")
    



# PROBAR ACTUALIZACION

print("\n===== ACTUALIZAR PERSONA EN EL TRIE =====")

nueva_persona = (
    200001,
    "Jose Alejandro",
    "Quispe Romero",
    23,
    "Andahuaylas",
    980
)

# Insertar primero la persona
trie.insertar(nueva_persona[2], nueva_persona)

# Cambiar su apellido
persona_actualizada = (
    200001,
    "Jose Alejandro",
    "Mendoza Romero",
    23,
    "Andahuaylas",
    980
)

resultado = trie.actualizar(
    nueva_persona[2],
    persona_actualizada
)

if resultado:
    print("Persona actualizada correctamente")
    print(trie.buscar_prefijo("MEN")[-1])
else:
    print("No se pudo actualizar")