"""Ejemplos de operadores de asignación compuesta y operador walrus.

Los operadores compuestos modifican una variable usando su valor actual.
Por ejemplo, `x += 3` equivale a `x = x + 3`. El operador walrus (`:=`)
asigna un valor dentro de una expresión y devuelve ese valor.

Ejecutar:
    python operadoresDeAsignacion.py

Salida esperada:
    8
    8
    5
    5
    15
    15
    7
    7
    3
    3
    9
    9
    3.0
    3.0
    10
    15
"""

x = 5
x = x + 3
print(x)  # 8

# `+=` suma y asigna en un solo paso.
y = 5
y += 3
print(y)  # 8

# Resta y asignación.
x = x - 3
print(x)  # 5
y -= 3
print(y)  # 5

# Multiplicación y asignación.
x = x * 3
print(x)  # 15
y *= 3
print(y)  # 15

# División entera y asignación.
x = x // 2
print(x)  # 7
y //= 2
print(y)  # 7

# Resto y asignación.
x = x % 4
print(x)  # 3
y %= 4
print(y)  # 3

# Potencia y asignación.
x = x ** 2
print(x)  # 9
y **= 2
print(y)  # 9

# División y asignación: el resultado es float.
x = x / 3
print(x)  # 3.0
y /= 3
print(y)  # 3.0

# El operador walrus `:=` asigna y devuelve el valor en la misma expresión.
print(y := 10)  # 10

# También puede usarse dentro de una condición. Aquí asigna 15 a `y`
# y después compara 15 > 10.
if (y := y + 5) > 10:
    print(y)  # 15
