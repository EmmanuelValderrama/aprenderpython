"""Ejemplo de estructuras condicionales if, elif y else.

Las condiciones se evalúan en orden y se ejecuta únicamente el primer
bloque cuya expresión sea verdadera. Si ninguna lo es, se ejecuta el
bloque `else` (si existe).

Ejecutar:
    python condicionales.py

Salida esperada:
    x es igual a y
"""

x = 5
y = 5
z = 1

# Primera condición: 5 > 5 es False, así que este bloque no se ejecuta.
if x > y:
    print("x es mayor a y")

# `elif` solo se comprueba si la condición anterior fue falsa.
# Aquí 5 == 5 es True, se ejecuta este bloque y se ignora el resto.
elif x == y:
    print("x es igual a y")

# Esta condición nunca se evalúa porque el elif anterior ya fue True.
elif x == 67 and y == 67:
    print("estoy loco")

# `else` se ejecuta solo si ninguna condición anterior fue verdadera.
else:
    print("Ninguna de las condiciones anteriores se cumplió")
