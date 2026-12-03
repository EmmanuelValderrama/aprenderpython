"""Ejemplos de operaciones aritméticas y precedencia de operadores.

Ejecutar:
    python operadores.py
"""

X = 5
y = 10

# Operadores aritméticos básicos.
print("suma", X + y)
print("resta", X - y)
print("multiplicacion", X * y)
print("division", y / X)

# `%` devuelve el resto de una división.
print("modulo o resto de la division", y % X)

# `**` eleva el primer valor a la potencia indicada.
print("potencia", y ** X)

# `//` realiza una división entera y descarta la parte decimal.
print("division entera", X // y)

# Esta expresión es verdadera si el resto de dividir por dos es cero.
par = 8
print("par", par % 2 == 0)

# Precedencia general, de mayor a menor:
# 1. Paréntesis
# 2. Exponentes
# 3. Multiplicación y división
# 4. Suma y resta
# 5. Comparaciones de identidad y pertenencia
# 6. Operadores lógicos
