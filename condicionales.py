"""Ejemplo de estructuras condicionales if, elif y else.

Las condiciones se evalúan en orden. Se ejecuta únicamente el primer bloque
cuya expresión sea verdadera.

Ejecutar:
    python condicionales.py
"""

x = 5
y = 5
z = 1

if x > y:
    print("x es mayor a y")

# Cuando la condición anterior no se cumple, elif permite comprobar otra.
elif x == y:
    print("x es igual a y")

elif x == 67 and y == 67:
    print("estoy loco")

# else se ejecuta si ninguna condición anterior fue verdadera.
else:
    print("Ninguna de las condiciones anteriores se cumplió")
