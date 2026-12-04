"""Ejemplos de operaciones aritméticas y precedencia de operadores.

Ejecutar:
    python operadores.py

Salida esperada:
    suma 15
    resta -5
    multiplicacion 50
    division 2.0
    modulo o resto de la division 0
    potencia 100000
    division entera 0
    par True
"""

X = 5
y = 10

# Operadores aritméticos básicos.
print("suma", X + y)              # 15
print("resta", X - y)             # -5
print("multiplicacion", X * y)    # 50

# `/` siempre devuelve un float, aunque la división sea exacta.
print("division", y / X)          # 2.0

# `%` devuelve el resto de la división entera.
print("modulo o resto de la division", y % X)  # 0

# `**` eleva el primer valor a la potencia indicada.
print("potencia", y ** X)         # 10^5 = 100000

# `//` divide y descarta la parte decimal (no redondea).
print("division entera", X // y)  # 0

# Un número es par si el resto de dividirlo por 2 es cero.
par = 8
print("par", par % 2 == 0)        # True

# Precedencia general, de mayor a menor:
# 1. Paréntesis
# 2. Exponentes
# 3. Multiplicación y división
# 4. Suma y resta
# 5. Comparaciones de identidad y pertenencia
# 6. Operadores lógicos (not, and, or)
