# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:20:11 2026

@author: ANTONNY
"""


class HeapMaximo:

    def __init__(self):
        self.datos = []
        self.comparaciones = 0

    # Intercambiar dos elementos
    def intercambiar(self, i, j):
        self.datos[i], self.datos[j] = self.datos[j], self.datos[i]

    # Insertar un registro
    def insertar(self, registro):

        self.datos.append(registro)

        indice = len(self.datos) - 1

        while indice > 0:

            padre = (indice - 1) // 2

            if self.datos[indice][5] > self.datos[padre][5]:
                self.intercambiar(indice, padre)
                indice = padre
            else:
                break

    # Eliminar la raíz (mayor puntaje)
    def eliminar_maximo(self):

        if len(self.datos) == 0:
            return None

        if len(self.datos) == 1:
            return self.datos.pop()

        maximo = self.datos[0]

        self.datos[0] = self.datos.pop()

        self.bajar(0)

        return maximo

    # Restaurar el orden del Heap
    def bajar(self, indice):

        mayor = indice
        izquierda = 2 * indice + 1
        derecha = 2 * indice + 2

        if izquierda < len(self.datos):
            self.comparaciones += 1

            if self.datos[izquierda][5] > self.datos[mayor][5]:
                mayor = izquierda

        if derecha < len(self.datos):
            self.comparaciones += 1

            if self.datos[derecha][5] > self.datos[mayor][5]:
                mayor = derecha

        if mayor != indice:

            self.intercambiar(indice, mayor)

            self.bajar(mayor)

    # Obtener los K mejores puntajes
    def obtener_top_k(self, k):

        resultado = []
        auxiliar = HeapMaximo()

        auxiliar.datos = self.datos.copy()

        cantidad = min(k, len(auxiliar.datos))

        for i in range(cantidad):

            persona = auxiliar.eliminar_maximo()

            resultado.append(persona)
            
        self.comparaciones = auxiliar.comparaciones

        return resultado
