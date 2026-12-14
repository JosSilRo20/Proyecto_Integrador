# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:56:26 2026

@author: ANTONNY
"""


class NodoTrie:

    def __init__(self, caracter=""):
        self.caracter = caracter
        self.hijos = []
        self.registros = []


class Trie:

    def __init__(self):
        self.raiz = NodoTrie()
        self.comparaciones = 0 

    # Buscar un hijo
    def obtener_hijo(self, nodo, caracter, contar=False):

        for hijo in nodo.hijos:

            if contar:
                self.comparaciones += 1

            if hijo.caracter == caracter:
                return hijo

        return None


    # Insertar apellido
    def insertar(self, apellido, registro):

        palabra = apellido.strip().upper()

        if palabra == "":
            return

        actual = self.raiz

        for caracter in palabra:

            hijo = self.obtener_hijo(actual, caracter)

            if hijo is None:
                hijo = NodoTrie(caracter)
                actual.hijos.append(hijo)

            actual = hijo

        actual.registros.append(registro)

    # Buscar por prefijo
    def buscar_prefijo(self, prefijo):
        self.comparaciones = 0

        palabra = prefijo.strip().upper()
        actual = self.raiz
        

        if palabra == "":
            return []

        for caracter in palabra:

            actual = self.obtener_hijo(actual, caracter, contar=True)

            if actual is None:
                return []

        resultados = []

        self.recopilar(actual, resultados)

        return resultados

    # Recopilar los registros encontrados
    def recopilar(self, nodo, resultados):

        resultados.extend(nodo.registros)

        for hijo in nodo.hijos:
            self.recopilar(hijo, resultados)


    def eliminar(self, apellido, codigo):

        palabra = apellido.strip().upper()
        actual = self.raiz

        for caracter in palabra:

            actual = self.obtener_hijo(actual, caracter)

            if actual is None:
                return False

        for i, registro in enumerate(actual.registros):

            if registro[0] == codigo:
                actual.registros.pop(i)
                return True

        return False
    
    
    def actualizar(self, apellido_anterior, nuevo_registro):

        eliminado = self.eliminar(
            apellido_anterior,
            nuevo_registro[0]
        )

        if eliminado:
            self.insertar(
                nuevo_registro[2],
                nuevo_registro
            )

            return True

        return False
    
    
    
    