"""Ejemplos de operadores de comparación y operadores lógicos.

Las comparaciones devuelven True o False. Se pueden combinar con
`and` (y), `or` (o) y `not` (negación).

Ejecutar:
    python aoperadoresDeComparaciom.py

Salida esperada:
    False
"""

x = 5
y = 3
z = 5

# Operadores disponibles:
# == igualdad
# != desigualdad
# >  mayor que
# <  menor que
# >= mayor o igual que
# <= menor o igual que

# `and` exige que ambas condiciones sean verdaderas.
# x > y es True, pero x > z es False (5 no es mayor que 5),
# así que el resultado completo es False.
print(x > y and x > z)

# Otros ejemplos que no se imprimen:
# x == z          -> True
# x != y          -> True
# x >= z          -> True
# not (x == y)    -> True
# x > y or x < y  -> True (basta con que una parte sea verdadera)
