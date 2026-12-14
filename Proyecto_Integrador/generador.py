# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 14:48:53 2026

@author: ANTONNY
"""


import csv
import random
import os
import time

# Cantidad de registros que vamos a generar
cantidad = 1000

# Cantidades para las pruebas de rendimiento
cantidades_prueba = [
    1000,
    10000,
    100000,
    500000,
    1000000
]

print("CANTIDADES DISPONIBLES PARA LAS PRUEBAS")

for numero in cantidades_prueba:
    print(numero, "registros")
    
# 2. Listas de nombres
nombres = [
    "Juan", "Maria", "Pedro", "Ana", "Jose",
    "Luis", "Carlos", "Lucia", "Rosa", "Miguel",
    "Alessia", "Fernando", "Daniela", "Jorge"
]

apellidos = [
    "Garcia", "Quispe", "Mendoza", "Lopez",
    "Torres", "Rojas", "Flores", "Sanchez",
    "Perez", "Huaman", "Romero", "Vargas"
]

ciudades = [
    "Cusco", "Lima", "Andahuaylas",
    "Abancay", "Arequipa", "Ayacucho",
    "Apurimac", "Chincheros"
]

# 3. Crear la carpeta de datos
ruta = os.path.dirname(os.path.abspath(__file__))
carpeta = os.path.join(ruta, "datos")

os.makedirs(carpeta, exist_ok=True)

# 4. Crear el archivo CSV
archivo = os.path.join(carpeta, "personas.csv")

inicio = time.time()            #PERMITE MEDIR EL TIEMPO DE EJECUCION

with open(archivo, "w", newline="", encoding="utf-8") as f:

    escritor = csv.writer(f)        #ESCRIBE INFORMACION EN UN CSV

    # Encabezados
    escritor.writerow([
        "Codigo", "Nombres", "Apellidos",
        "Edad", "Ciudad", "Puntaje"
    ])

    # Generar personas
    for i in range(cantidad):           #REPITE EL PROCESO SEGUN LA CANTIDAD INDICADA

        codigo = 100001 + i

        nombre = random.choice(nombres)
        apellido = random.choice(apellidos)

        nombre_completo = nombre + " " + random.choice(nombres)
        apellido_completo = apellido + " " + random.choice(apellidos)

        edad = random.randint(18, 70)
        ciudad = random.choice(ciudades)        #SELECCIONA UN ELEMENTO ALEATORIO
        puntaje = random.randint(0, 1000)       #GENERA UN NUMERO ALEATORIO

        escritor.writerow([
            codigo,
            nombre_completo,
            apellido_completo,
            edad,
            ciudad,
            puntaje
        ])

fin = time.time()

print("================================")
print("GENERADOR DE PERSONAS")
print("================================")
print("Registros generados:", cantidad)
print("Archivo creado:", archivo)
print("Tiempo empleado:", round(fin - inicio, 4), "segundos")
print("Proceso finalizado correctamente")
