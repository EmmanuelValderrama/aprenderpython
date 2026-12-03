"""Comparación de dos ciclos while para mostrar el orden de `break`.

Este archivo demuestra que el lugar de la comprobación determina si se
procesa o imprime el valor antes de terminar el ciclo.

Ejecutar:
    python while.py
"""

# Ejemplo original: se imprime el valor antes de comprobar si debe terminar.
i = 1
while i <= 10:
    print(i)

    # Cuando i es 5, el ciclo termina después de haberlo impreso.
    if i == 5:
        break

    i += 1

# Ejemplo comparativo: se reinicia el contador y se comprueba primero.
i = 1
while i <= 10:
    # Al llegar a 5, el ciclo termina sin ejecutar print ni incrementar.
    if i == 5:
        break

    print(i)
    i += 1
