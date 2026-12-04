"""Comparación de dos ciclos while para mostrar el orden de `break`.

`break` termina el ciclo inmediatamente. El lugar donde se coloca
determina si el valor se imprime (o se incrementa) antes de salir.

Ejecutar:
    python while.py

Salida esperada:
    1
    2
    3
    4
    5
    1
    2
    3
    4
"""

# Ejemplo 1: se imprime el valor antes de comprobar si debe terminar.
i = 1
while i <= 10:
    print(i)

    # Cuando i es 5, el ciclo termina después de haberlo impreso.
    if i == 5:
        break

    # El incremento no se ejecuta cuando se llega a 5 por el break.
    i += 1

# Ejemplo comparativo: se reinicia el contador y se comprueba primero.
i = 1
while i <= 10:
    # Al llegar a 5, el ciclo termina sin ejecutar print ni incrementar.
    if i == 5:
        break

    print(i)
    i += 1
