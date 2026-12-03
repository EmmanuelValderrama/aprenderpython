"""Ejemplos de operadores de asignación compuesta y operador walrus.

Los operadores compuestos modifican una variable usando su valor actual.
Por ejemplo, `x += 3` equivale a `x = x + 3`.

Ejecutar:
    python operadoresDeAsignacion.py
"""

x = 5
x = x + 3
print(x)

y = 5
 y += 3
print(y)

# Resta y asignación.
x = x - 3
print(x)
y -= 3
print(y)

# Multiplicación y asignación.
x = x * 3
print(x)
y *= 3
print(y)

# División entera y asignación.
x = x // 2
print(x)
y //= 2
print(y)

# Resto y asignación.
x = x % 4
print(x)
y %= 4
print(y)

# Potencia y asignación.
x = x ** 2
print(x)
y **= 2
print(y)

# División y asignación.
x = x / 3
print(x)
y /= 3
print(y)

# El operador walrus `:=` asigna un valor dentro de una expresión.
print(y := 10)

# Puede ser útil en una condición, aunque no es obligatorio:
if (y := y + 5) > 10:
    print(y)
