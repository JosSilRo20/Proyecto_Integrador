# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 14:55:35 2026

@author: ANTONNY
"""


class NodoAVL:
    def __init__(self, registro):
        self.codigo = registro[0]
        self.registro = registro

        self.izquierda = None
        self.derecha = None
        self.altura = 1


class ArbolAVL:

    def obtener_altura(self, nodo):
        if nodo is None:
            return 0
        return nodo.altura

    def obtener_balance(self, nodo):
        if nodo is None:
            return 0

        return (self.obtener_altura(nodo.izquierda) -
                self.obtener_altura(nodo.derecha))

    def rotacion_derecha(self, y):
        x = y.izquierda
        auxiliar = x.derecha

        x.derecha = y
        y.izquierda = auxiliar

        y.altura = 1 + max(
            self.obtener_altura(y.izquierda),
            self.obtener_altura(y.derecha)
        )

        x.altura = 1 + max(
            self.obtener_altura(x.izquierda),
            self.obtener_altura(x.derecha)
        )

        return x

    def rotacion_izquierda(self, x):
        y = x.derecha
        auxiliar = y.izquierda

        y.izquierda = x
        x.derecha = auxiliar

        x.altura = 1 + max(
            self.obtener_altura(x.izquierda),
            self.obtener_altura(x.derecha)
        )

        y.altura = 1 + max(
            self.obtener_altura(y.izquierda),
            self.obtener_altura(y.derecha)
        )

        return y

    def insertar(self, raiz, registro):

        if raiz is None:
            return NodoAVL(registro)

        codigo = registro[0]

        if codigo < raiz.codigo:
            raiz.izquierda = self.insertar(
                raiz.izquierda, registro
            )

        elif codigo > raiz.codigo:
            raiz.derecha = self.insertar(
                raiz.derecha, registro
            )

        else:
            return raiz

        raiz.altura = 1 + max(
            self.obtener_altura(raiz.izquierda),
            self.obtener_altura(raiz.derecha)
        )

        balance = self.obtener_balance(raiz)

        # Caso izquierda - izquierda
        if balance > 1 and codigo < raiz.izquierda.codigo:
            return self.rotacion_derecha(raiz)

        # Caso derecha - derecha
        if balance < -1 and codigo > raiz.derecha.codigo:
            return self.rotacion_izquierda(raiz)

        # Caso izquierda - derecha
        if balance > 1 and codigo > raiz.izquierda.codigo:
            raiz.izquierda = self.rotacion_izquierda(
                raiz.izquierda
            )
            return self.rotacion_derecha(raiz)

        # Caso derecha - izquierda
        if balance < -1 and codigo < raiz.derecha.codigo:
            raiz.derecha = self.rotacion_derecha(
                raiz.derecha
            )
            return self.rotacion_izquierda(raiz)

        return raiz

    def buscar(self, raiz, codigo):

        self.comparaciones = 0
        self.nodos_visitados = 0

        while raiz is not None:

            self.nodos_visitados += 1

            self.comparaciones += 1
            if codigo == raiz.codigo:
                return raiz

            self.comparaciones += 1
            if codigo < raiz.codigo:
                raiz = raiz.izquierda
            else:
                raiz = raiz.derecha

        return None

    def recorrer_inorden(self, raiz):

        if raiz is not None:
            yield from self.recorrer_inorden(raiz.izquierda)
            yield raiz.registro
            yield from self.recorrer_inorden(raiz.derecha)
            
            
    def buscar_intervalo(self, raiz, minimo, maximo):

        resultados = []

        if raiz is not None:

            if minimo < raiz.codigo:
                resultados += self.buscar_intervalo(
                    raiz.izquierda, minimo, maximo
                )

            if minimo <= raiz.codigo <= maximo:
                resultados.append(raiz.registro)

            if maximo > raiz.codigo:
                resultados += self.buscar_intervalo(
                    raiz.derecha, minimo, maximo
                )

        return resultados



    def recorrer_descendente(self, raiz):

        if raiz is not None:

            yield from self.recorrer_descendente(raiz.derecha)

            yield raiz.registro

            yield from self.recorrer_descendente(raiz.izquierda)
            
            
            
            
    def actualizar(self, raiz, codigo, nuevo_registro):

        nodo = self.buscar(raiz, codigo)

        if nodo is not None:
            nodo.registro = nuevo_registro
            return True

        return False
    
    
    def obtener_minimo(self, raiz):

        actual = raiz

        while actual.izquierda is not None:
            actual = actual.izquierda

        return actual

    def eliminar(self, raiz, codigo):

        if raiz is None:
            return raiz

        if codigo < raiz.codigo:
            raiz.izquierda = self.eliminar(raiz.izquierda, codigo)

        elif codigo > raiz.codigo:
            raiz.derecha = self.eliminar(raiz.derecha, codigo)

        else:

            if raiz.izquierda is None:
                return raiz.derecha

            elif raiz.derecha is None:
                return raiz.izquierda

            sucesor = self.obtener_minimo(raiz.derecha)

            raiz.registro = sucesor.registro
            raiz.codigo = sucesor.codigo

            raiz.derecha = self.eliminar(
                raiz.derecha, sucesor.codigo
            )

        if raiz is None:
            return raiz

        raiz.altura = 1 + max(
            self.obtener_altura(raiz.izquierda),
            self.obtener_altura(raiz.derecha)
        )

        balance = self.obtener_balance(raiz)

        # Caso izquierda-izquierda
        if balance > 1 and self.obtener_balance(raiz.izquierda) >= 0:
            return self.rotacion_derecha(raiz)

        # Caso izquierda-derecha
        if balance > 1 and self.obtener_balance(raiz.izquierda) < 0:
            raiz.izquierda = self.rotacion_izquierda(raiz.izquierda)
            return self.rotacion_derecha(raiz)

        # Caso derecha-derecha
        if balance < -1 and self.obtener_balance(raiz.derecha) <= 0:
            return self.rotacion_izquierda(raiz)

        # Caso derecha-izquierda
        if balance < -1 and self.obtener_balance(raiz.derecha) > 0:
            raiz.derecha = self.rotacion_derecha(raiz.derecha)
            return self.rotacion_izquierda(raiz)

        return raiz
    
    
    
    
    def verificar_equilibrio(self, raiz):

        if raiz is None:
            return True

        balance = self.obtener_balance(raiz)

        if balance < -1 or balance > 1:
            return False

        izquierda = self.verificar_equilibrio(raiz.izquierda)
        derecha = self.verificar_equilibrio(raiz.derecha)

        return izquierda and derecha
    
    
    