"""Ejemplos de tipos numéricos y conversiones.

Python incluye números enteros, de punto flotante y complejos. También
muestra cómo obtener tipos y generar números aleatorios.

Ejecutar:
    python numerros.py
"""

x = 1
y = 2.5
z = 1j

print(type(x))
print(type(y))
print(type(z))

positivo = 2
negatqivo = -2
print(type(positivo))
print(type(negatqivo))

# float() convierte un número entero a punto flotante.
xf = float(x)
print(type(xf))
print(xf)

# int() convierte un número compatible a entero.
ye = int(y)
print(type(ye))
print(ye)

entero = 5
flotante = 5.5
complejor = 1j

entero_complejo = complex(entero)
flotante_complejo = complex(flotante)

# La conversión desde un número complejo a entero no está disponible
# automáticamente porque implicaría perder información.

import random

# randrange(a, b) incluye a y excluye b.
print(random.randrange(1, 10))
