"""Ejemplos de tipos booleanos y comprobaciones de tipo.

Un booleano solo puede valer True o False. isinstance(valor, tipo)
devuelve True si el valor pertenece al tipo indicado (o a una subclase).

Ejecutar:
    python booleans.py

Salida esperada:
    True
    False
    True
    True
    False
"""

# 123 es un entero, así que pertenece al tipo int.
x = 123
print(isinstance(x, int))  # True

# 123.5 es float, no int: la comprobación devuelve False.
x = 123.5
print(isinstance(x, int))  # False

# Nota: bool es una subclase de int, por lo que isinstance(True, int)
# también devuelve True.
print(isinstance(True, bool))  # True
print(isinstance(True, int))  # True

# type() is int comprueba que el tipo sea exactamente int, sin subclases.
print(type(True) is int)  # False
