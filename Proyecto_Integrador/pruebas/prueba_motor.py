
import os
import time

from motor_indexacion import MotorIndexacion


# ==========================================
# CONFIGURACION
# ==========================================

ruta = os.path.dirname(os.path.abspath(__file__))
archivo = os.path.join(ruta, "datos", "personas.csv")

motor = MotorIndexacion()


# ==========================================
# CARGAR DATOS
# ==========================================

print("\n===== MOTOR DE INDEXACION =====")

inicio = time.perf_counter()

motor.cargar_datos(archivo)

fin = time.perf_counter()

print("\n===== TIEMPOS DE CONSTRUCCION =====")

print("Lectura del CSV:",
      round(motor.tiempo_lectura, 6), "segundos")

print("Construccion del AVL:",
      round(motor.tiempo_avl, 6), "segundos")

print("Construccion del Trie:",
      round(motor.tiempo_trie, 6), "segundos")

print("Construccion del Heap:",
      round(motor.tiempo_heap, 6), "segundos")

print("Registros cargados:", len(motor.registros))
print("Tiempo de carga:", round(fin - inicio, 6), "segundos")


# ==========================================
# BUSQUEDA POR CODIGO
# ==========================================

print("\n===== BUSQUEDA POR CODIGO =====")

codigo_buscar = 100500

inicio = time.perf_counter()

nodo = motor.buscar_codigo(codigo_buscar)

fin = time.perf_counter()

print("Tiempo de busqueda AVL:",
      round(fin - inicio, 8), "segundos")

print("Comparaciones realizadas:",
      motor.avl.comparaciones)

print("Nodos visitados:",
      motor.avl.nodos_visitados)

if nodo:
    print("Registro encontrado:", nodo.registro)
else:
    print("No se encontro el registro")


# ==========================================
# BUSQUEDA POR APELLIDO
# ==========================================

print("\n===== BUSQUEDA POR APELLIDO =====")

prefijo = "QUI"

inicio = time.perf_counter()

resultados = motor.buscar_apellido(prefijo)

fin = time.perf_counter()

print("Tiempo de busqueda Trie:",
      round(fin - inicio, 8), "segundos")

print("Comparaciones de caracteres:",
      motor.trie.comparaciones)

print("Prefijo buscado:", prefijo)
print("Personas encontradas:", len(resultados))

for persona in resultados[:10]:
    print(persona)


# ==========================================
# TOP 5 MEJORES PUNTAJES
# ==========================================

print("\n===== TOP K MEJORES PUNTAJES =====")

while True:
    try:
        k = int(input("Ingrese la cantidad de mejores puntajes: "))

        if 1 <= k <= len(motor.registros):
            break
        else:
            print("Ingrese una cantidad válida.")

    except ValueError:
        print("Ingrese un número entero.")

inicio = time.perf_counter()

mejores = motor.obtener_top_k(k)

fin = time.perf_counter()

print("Tiempo de recuperacion Heap:",
      round(fin - inicio, 8), "segundos")

print("Comparaciones de puntajes:",
      motor.heap.comparaciones)

for persona in mejores:
    print(persona)


# ==========================================
# ACTUALIZACION DE REGISTRO
# ==========================================

print("\n===== ACTUALIZACION DE REGISTRO =====")

codigo_actualizar = 100500

nodo = motor.buscar_codigo(codigo_actualizar)

if nodo:

    registro_anterior = nodo.registro

    print("Registro anterior:")
    print(registro_anterior)

    # Mantener el mismo codigo e identificar los nuevos datos
    nuevo_registro = (
        registro_anterior[0],
        "PERSONA ACTUALIZADA",
        "APELLIDO ACTUALIZADO",
        registro_anterior[3],
        registro_anterior[4],
        950
    )

    actualizado = motor.actualizar(
        codigo_actualizar,
        nuevo_registro
    )

    print("Actualizacion realizada:", actualizado)

    nodo_actualizado = motor.buscar_codigo(codigo_actualizar)

    if nodo_actualizado:
        print("Registro actualizado:")
        print(nodo_actualizado.registro)

else:
    print("No existe el codigo para actualizar")


# ==========================================
# COMPROBAR ACTUALIZACION EN EL TRIE
# ==========================================

print("\n===== COMPROBACION DE ACTUALIZACION EN TRIE =====")

resultado_trie = motor.buscar_apellido("APELLIDO ACTUALIZADO")

print("Resultados encontrados:", len(resultado_trie))

for persona in resultado_trie:
    print(persona)


# ==========================================
# COMPROBAR ACTUALIZACION EN EL HEAP
# ==========================================

print("\n===== COMPROBACION DE ACTUALIZACION EN HEAP =====")

mejores_actualizados = motor.obtener_top_k(5)

for persona in mejores_actualizados:
    print(persona)


# ==========================================
# BUSQUEDA POR INTERVALO
# ==========================================

print("\n===== BUSQUEDA POR INTERVALO =====")

resultados_intervalo = motor.buscar_intervalo(100100, 100200)

print("Cantidad de registros encontrados:", len(resultados_intervalo))

for persona in resultados_intervalo[:10]:
    print(persona)


# ==========================================
# RECORRIDO ASCENDENTE
# ==========================================

print("\n===== RECORRIDO ASCENDENTE =====")

ascendente = list(motor.obtener_ascendente())

print("Total de registros:", len(ascendente))

for persona in ascendente[:10]:
    print(persona)


# ==========================================
# RECORRIDO DESCENDENTE
# ==========================================

print("\n===== RECORRIDO DESCENDENTE =====")

descendente = list(motor.obtener_descendente())

print("Total de registros:", len(descendente))

for persona in descendente[:10]:
    print(persona)


# ==========================================
# ELIMINACION DE REGISTRO
# ==========================================

print("\n===== ELIMINACION DE REGISTRO =====")

codigo_eliminar = 100500

eliminado = motor.eliminar(codigo_eliminar)

print("Eliminacion realizada:", eliminado)

verificacion = motor.buscar_codigo(codigo_eliminar)

if verificacion is None:
    print("El registro fue eliminado correctamente")
else:
    print("El registro todavia existe")


# ==========================================
# RESUMEN FINAL
# ==========================================

print("\n===== RESUMEN FINAL =====")

print("Registros restantes:", len(motor.registros))

print("\nPRUEBAS FINALIZADAS")



