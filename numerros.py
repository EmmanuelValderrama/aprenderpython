"""Ejemplos de tipos numéricos, conversiones y números aleatorios.

Python tiene tres tipos numéricos integrados:
- int: números enteros (sin decimales).
- float: números de punto flotante (con decimales).
- complex: números complejos (con parte imaginaria, terminados en `j`).

También muestra cómo consultar el tipo con type(), convertir entre tipos
con float(), int() y complex(), y generar enteros aleatorios con random.

Ejecutar:
    python numerros.py

Salida esperada (el último valor cambia en cada ejecución):
    <class 'int'>
    <class 'float'>
    <class 'complex'>
    <class 'int'>
    <class 'int'>
    <class 'float'>
    1.0
    <class 'int'>
    2
    <un entero entre 1 y 9>
"""

x = 1       # int: entero
y = 2.5     # float: decimal
z = 1j      # complex: 1j es la unidad imaginaria

# type() devuelve la clase del valor recibido.
print(type(x))
print(type(y))
print(type(z))

# El signo no cambia el tipo: ambos son int.
positivo = 2
negativo = -2
print(type(positivo))
print(type(negativo))

# float() convierte un número entero a punto flotante.
xf = float(x)
print(type(xf))
print(xf)  # 1.0

# int() trunca la parte decimal (no redondea): int(2.5) == 2.
ye = int(y)
print(type(ye))
print(ye)  # 2

entero = 5
flotante = 5.5
complejo = 1j

# complex() crea un número complejo. Si recibe un número real, su parte
# imaginaria es 0.
entero_complejo = complex(entero)
flotante_complejo = complex(flotante)

# La conversión desde un número complejo a entero no está disponible
# automáticamente porque implicaría perder la parte imaginaria.

import random

# randrange(a, b) devuelve un entero en el rango [a, b): incluye `a`
# y excluye `b`. Por eso el resultado está entre 1 y 9.
print(random.randrange(1, 10))
