# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:26:13 2026

@author: ANTONNY
"""


import csv
import os
import time

from estructuras.arbol_avl import ArbolAVL
from estructuras.arbol_trie import Trie
from estructuras.arbol_heap import HeapMaximo


class MotorIndexacion:

    def __init__(self):

        self.avl = ArbolAVL()
        self.raiz = None

        self.trie = Trie()
        self.heap = HeapMaximo()

        # Almacenamiento principal de registros
        self.registros = []

    # Cargar datos del CSV
    def cargar_datos(self, archivo):

        # LECTURA DEL ARCHIVO CSV
        inicio = time.perf_counter()

        datos = []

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
                # Validar puntaje
                if not 0 <= registro[5] <= 1000:
                    continue

                # Validar edad
                if registro[3] < 0:
                    continue

                # Validar nombres y apellidos
                if not registro[1].strip() or not registro[2].strip():
                    continue

                # Validar ciudad
                if not registro[4].strip():
                    continue

                datos.append(registro)

        self.tiempo_lectura = time.perf_counter() - inicio

        # CONSTRUCCION DEL AVL
        inicio = time.perf_counter()

        posicion_inicial = len(self.registros)

        for registro in datos:

            if self.avl.buscar(self.raiz, registro[0]) is None:

                self.raiz = self.avl.insertar(
                    self.raiz, registro
                )

                self.registros.append(registro)

        self.tiempo_avl = time.perf_counter() - inicio

        # CONSTRUCCION DEL TRIE
        inicio = time.perf_counter()

        for i in range(posicion_inicial, len(self.registros)):

            registro = self.registros[i]
            self.trie.insertar(registro[2], registro)

        self.tiempo_trie = time.perf_counter() - inicio

        # CONSTRUCCION DEL HEAP
        inicio = time.perf_counter()

        for i in range(posicion_inicial, len(self.registros)):

            self.heap.insertar(self.registros[i])

        self.tiempo_heap = time.perf_counter() - inicio

    # Insertar en las tres estructuras
    def insertar(self, registro):

        # Validar puntaje
        if not 0 <= registro[5] <= 1000:
            return False

        # Validar edad
        if registro[3] < 0:
            return False

        # Validar nombres y apellidos
        if not registro[1].strip() or not registro[2].strip():
            return False

        # Validar ciudad
        if not registro[4].strip():
            return False
        
        # Evitar códigos duplicados
        if self.avl.buscar(self.raiz, registro[0]) is not None:
            return False

        self.raiz = self.avl.insertar(self.raiz, registro)
        self.trie.insertar(registro[2], registro)
        self.heap.insertar(registro)
        self.registros.append(registro)

        return True

    def actualizar(self, codigo, nuevo_registro):

        # Validar puntaje
        if not 0 <= nuevo_registro[5] <= 1000:
            return False

        # Validar edad
        if nuevo_registro[3] < 0:
            return False

        # Validar nombres y apellidos
        if not nuevo_registro[1].strip() or not nuevo_registro[2].strip():
            return False

        # Validar ciudad
        if not nuevo_registro[4].strip():
            return False
        
        nodo = self.avl.buscar(self.raiz, codigo)

        if nodo is None:
            return False

        # El código funciona como identificador y no debe cambiar
        if nuevo_registro[0] != codigo:
            return False

        registro_anterior = nodo.registro

        # Actualizar apellido en el Trie
        self.trie.eliminar(registro_anterior[2], codigo)

        # Actualizar registro en el AVL
        self.avl.actualizar(self.raiz, codigo, nuevo_registro)

        # Insertar el nuevo apellido en el Trie
        self.trie.insertar(nuevo_registro[2], nuevo_registro)

        # Actualizar almacenamiento principal
        for i in range(len(self.registros)):
            if self.registros[i][0] == codigo:
                self.registros[i] = nuevo_registro
                break

        # Reconstruir el Heap para mantener los puntajes actualizados
        self.heap = HeapMaximo()
        for persona in self.registros:
            self.heap.insertar(persona)

        return True

    def eliminar(self, codigo):
        nodo = self.avl.buscar(self.raiz, codigo)

        if nodo is None:
            return False

        registro = nodo.registro

        # Eliminar del AVL
        self.raiz = self.avl.eliminar(self.raiz, codigo)

        # Eliminar del Trie
        self.trie.eliminar(registro[2], codigo)

        # Eliminar del almacenamiento principal
        for i in range(len(self.registros)):
            if self.registros[i][0] == codigo:
                self.registros.pop(i)
                break

        # Reconstruir el Heap
        self.heap = HeapMaximo()
        for persona in self.registros:
            self.heap.insertar(persona)

        return True

    # Buscar por código
    def buscar_codigo(self, codigo):

        return self.avl.buscar(self.raiz, codigo)

    # Buscar por apellido
    def buscar_apellido(self, prefijo):

        return self.trie.buscar_prefijo(prefijo)

    # Obtener Top K
    def obtener_top_k(self, k):

        return self.heap.obtener_top_k(k)
    
    
    def buscar_intervalo(self, minimo, maximo):
        return self.avl.buscar_intervalo(
            self.raiz, minimo, maximo
        )

    def obtener_ascendente(self):
        return self.avl.recorrer_inorden(self.raiz)

    def obtener_descendente(self):
        return self.avl.recorrer_descendente(self.raiz)


