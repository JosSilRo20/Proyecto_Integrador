# Motor de Indexación y Búsqueda Eficiente de Grandes Volúmenes de Datos

## 1. Descripción del proyecto

Este proyecto consiste en el diseño e implementación de un motor de indexación y búsqueda eficiente de grandes volúmenes de datos utilizando estructuras de datos desarrolladas en Python.

El sistema permite administrar registros ficticios de personas y realizar operaciones de búsqueda, consulta, actualización, eliminación y recuperación de información.

Para mejorar el rendimiento de las operaciones se implementaron tres estructuras de datos:

- **Árbol AVL:** permite realizar búsquedas por código, búsquedas por intervalos y recorridos ordenados.
- **Trie:** permite realizar búsquedas de personas mediante prefijos de apellidos.
- **Heap máximo:** permite obtener los registros con los puntajes más altos sin ordenar todos los datos.

El proyecto contempla pruebas experimentales con diferentes cantidades de registros, desde 1,000 hasta 1,000,000, para evaluar el rendimiento de las estructuras implementadas.

## 2. Objetivos

### Objetivo general

Implementar un motor de indexación y búsqueda eficiente mediante estructuras de datos, capaz de administrar grandes volúmenes de registros y ejecutar operaciones de consulta y modificación.

### Objetivos específicos

- Implementar un árbol AVL para la búsqueda y organización de registros por código.
- Implementar un Trie para la búsqueda por prefijos de apellidos.
- Implementar un Heap máximo para obtener los registros con mejores puntajes.
- Desarrollar un generador de registros ficticios en formato CSV.
- Implementar operaciones de inserción, actualización y eliminación.
- Evaluar el rendimiento del sistema con diferentes cantidades de registros.
- Comparar las estructuras implementadas con métodos convencionales.

## 3. Tecnologías utilizadas

| Tecnología | Utilidad |
|---|---|
| Python 3 | Lenguaje de programación |
| CSV | Almacenamiento de registros |
| Spyder / Anaconda | Entorno de desarrollo y ejecución |
| Árbol AVL | Búsqueda por código y recorridos |
| Trie | Búsqueda por prefijos |
| Heap máximo | Obtención de los mejores puntajes |
| Matplotlib | Generación de gráficos experimentales |

## 4. Estructuras de datos implementadas

### 4.1. Árbol AVL

Se utiliza para organizar los registros según su código único. Mantiene el equilibrio del árbol mediante rotaciones, permitiendo realizar búsquedas y recorridos de manera eficiente.

Operaciones principales:

- Inserción.
- Búsqueda por código.
- Búsqueda por intervalos.
- Recorrido ascendente.
- Recorrido descendente.
- Actualización y eliminación.

### 4.2. Trie

Se utiliza para realizar búsquedas de apellidos mediante prefijos. Permite encontrar los registros cuyos apellidos comienzan con una determinada secuencia de caracteres.

Operaciones principales:

- Inserción de apellidos.
- Búsqueda por prefijo.
- Actualización de apellidos.
- Eliminación de registros.

### 4.3. Heap máximo

Se utiliza para obtener los registros con los puntajes más altos. La estructura mantiene el elemento de mayor prioridad en la raíz.

Operaciones principales:

- Inserción.
- Eliminación del máximo.
- Obtención de los mejores K registros.

## 5. Funcionalidades del sistema

El motor de indexación permite:

1. Cargar registros desde un archivo CSV.
2. Buscar personas por código.
3. Buscar registros por intervalos de códigos.
4. Buscar personas por prefijo de apellido.
5. Obtener los mejores K puntajes.
6. Mostrar registros en orden ascendente.
7. Mostrar registros en orden descendente.
8. Insertar nuevos registros.
9. Actualizar registros existentes.
10. Eliminar registros de las estructuras de datos.
11. Medir tiempos de ejecución y consumo de memoria.

## 6. Estructura del proyecto

La organización general recomendada es la siguiente. Conserva los nombres reales de tus scripts de prueba y ajusta esta lista si tu carpeta tiene otros nombres.

```text
Proyecto_Integrador/
│
├── datos/
│   ├── personas_prueba.csv
│   └── README_datos.txt
│
├── estructuras/
│   ├── __init__.py
│   ├── arbol_avl.py
│   ├── arbol_trie.py
│   └── arbol_heap.py
│
├── resultados/
│   ├── tablas_resultados.csv
│   ├── resultados_indexacion.csv
│   ├── resultados_busquedas.csv
│   ├── resultados_modificaciones.csv
│   ├── resultados_comparaciones.csv
│   ├── resultados_intervalos.csv
│   ├── resultados_orden_avl.csv
│   └── LEEME.txt
│
├── graficos/
│   ├── grafico_indexacion.png
│   ├── grafico_memoria.png
│   ├── grafico_busquedas.png
│   ├── grafico_modificaciones.png
│   ├── grafico_comparacion.png
│   ├── grafico_intervalos_recorridos.png
│   ├── grafico_orden_insercion_avl.png
│   └── grafico_comparaciones_detalladas.png
│
├── generador.py
├── motor_indexacion.py
├── prueba_motor.py
├── README.md
└── .gitignore
```

## 7. Generación de datos

El proyecto cuenta con un generador de registros ficticios que permite crear archivos CSV con diferentes cantidades de personas.

Cada registro contiene los siguientes campos:

| Campo | Descripción |
|---|---|
| Código | Identificador único de la persona |
| Nombres | Nombres ficticios |
| Apellidos | Apellidos ficticios |
| Edad | Edad de la persona |
| Ciudad | Ciudad de procedencia |
| Puntaje | Puntaje entre 0 y 1000 |

Para las pruebas experimentales se consideran los siguientes tamaños:

- 1,000 registros.
- 10,000 registros.
- 100,000 registros.
- 500,000 registros.
- 1,000,000 de registros.

## 8. Instalación y ejecución

### Requisitos

- Python 3 instalado.
- Spyder o cualquier editor compatible con Python.
- Los archivos del proyecto organizados en sus respectivas carpetas.

### Ejecución

**Paso 1.** Descargar o clonar el repositorio.

**Paso 2.** Abrir la carpeta del proyecto en Spyder.

**Paso 3.** Ejecutar el generador de datos para crear el archivo CSV, si todavía no existe:

```bash
python generador.py
```

**Paso 4.** Ejecutar el motor de pruebas:

```bash
python prueba_motor.py
```

El programa permitirá observar los resultados de las búsquedas, consultas y operaciones implementadas.

**Importante:** Ejecuta los comandos desde la carpeta principal del proyecto. Los nombres de los scripts deben coincidir con los archivos existentes.

## 9. Pruebas experimentales

Se realizaron pruebas para evaluar el rendimiento del sistema con diferentes cantidades de registros.

Se analizaron los siguientes aspectos:

- Tiempo de indexación.
- Consumo de memoria.
- Tiempo de búsqueda por código.
- Tiempo de búsqueda por prefijo de apellido.
- Tiempo para obtener los mejores cinco puntajes.
- Tiempo de inserción, actualización y eliminación.
- Búsqueda por intervalos.
- Recorridos ascendentes y descendentes.
- Comportamiento del árbol AVL según el orden de inserción.
- Comparación con métodos convencionales.

Los resultados se encuentran almacenados en la carpeta `resultados/` y sus representaciones gráficas en `graficos/`.

## 10. Resultados

Los experimentos permitieron evaluar el comportamiento de las estructuras de datos al incrementar el volumen de información.

En las comparaciones realizadas con un millón de registros se observaron mejoras en las operaciones de búsqueda por código, búsqueda por prefijo y obtención de los mejores puntajes frente a los métodos convencionales utilizados como referencia.

Los resultados completos, sus tablas y gráficos se encuentran en las carpetas correspondientes.

## 11. Consideraciones

- Los registros generados son ficticios y se utilizan únicamente con fines académicos.
- Los códigos de las personas deben ser únicos.
- El archivo CSV de prueba debe ser de tamaño reducido.
- El conjunto completo de un millón de registros puede generarse mediante el generador, por lo que no es necesario incluirlo en el repositorio.
- Las estructuras AVL, Trie y Heap fueron implementadas para este proyecto sin reemplazarlas por estructuras equivalentes de bibliotecas que resuelvan directamente las operaciones evaluadas.

## 12. Autoría

**Proyecto:** Proyecto Integrador de Algoritmos y Estructuras de Datos.

**Tema:** Motor de indexación y búsqueda eficiente de grandes volúmenes de datos.

**Lenguaje:** Python.

**Institución:** Universidad Nacional José María Arguedas.

**Carrera:** Ingeniería de Sistemas e Informática.

**Año:** 2026.
