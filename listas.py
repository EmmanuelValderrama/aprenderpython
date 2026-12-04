"""Ejemplos de estructuras de datos integradas en Python.

Demuestra las cuatro colecciones integradas principales:
- list: ordenada y modificable.
- tuple: ordenada e inmutable.
- dict: pares clave-valor, modificable.
- set: sin orden garantizado y sin duplicados.

Ejecutar:
    python listas.py

Salida esperada (el orden del conjunto puede variar):
    lista: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    tupla: ('a', 'b', 'c')
    diccionario: {'nombre': 'Emmanuel', 'apellido': 'nose'}
    conjunto: {1, 2, 3, 4, 5, 6, 7, 8, 9}
"""

# Las listas son ordenadas y permiten modificar sus elementos.
# Se escriben entre corchetes y admiten duplicados.
lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Las tuplas son ordenadas, pero sus elementos no pueden modificarse
# después de crearlas. Se escriben entre paréntesis.
tupla = ("a", "b", "c")

# Los diccionarios almacenan pares clave-valor y permiten modificarse.
# Se escriben entre llaves con la forma {clave: valor}.
persona = {"nombre": "Emmanuel", "apellido": "nose"}

# Los conjuntos no mantienen un orden garantizado y eliminan duplicados.
# Se escriben entre llaves, pero sin pares clave-valor.
conjunto = {1, 2, 3, 4, 5, 6, 7, 8, 9}

# print() muestra la representación de cada estructura.
print("lista:", lista)
print("tupla:", tupla)
print("diccionario:", persona)
print("conjunto:", conjunto)
