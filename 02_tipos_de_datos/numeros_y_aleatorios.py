"""Ejemplifica int, float y complex, conversiones de tipo y un entero aleatorio."""

x = 1
y = 2.5
z = 1j

print(type(x))
print(type(y))
print(type(z))

positivo = 2
negativo = -2
print(type(positivo))
print(type(negativo))

xf = float(x)
print(type(xf))
print(xf)

ye = int(y)
print(type(ye))
print(ye)

entero = 5
flotante = 5.5
complejo = 1j

entero_complejo = complex(entero)
flotante_complejo = complex(flotante)

import random

print(random.randrange(1, 10))
