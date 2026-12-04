"""Ejemplos de asignación múltiple y asignación encadenada.

La asignación múltiple desempaqueta varios valores en varias variables
en una sola línea. La asignación encadenada da el mismo valor a todas
las variables indicadas.

Ejecutar:
    python asignacionesMultiples.py

Salida esperada:
    manzana 2 True
    False False False
"""

# El número de nombres debe coincidir con el número de valores.
# Cada nombre recibe el valor que ocupa su misma posición.
x, y, z = "manzana", 2, True
print(x, y, z)  # manzana 2 True

# Asignación encadenada: las tres variables apuntan al mismo valor.
a = b = c = False
print(a, b, c)  # False False False
