"""Compara dos ciclos while y muestra cómo cambia la posición de break."""

# Ejemplo original: imprime el valor antes de comprobar si debe terminar.
i = 1

while i <= 10:
    print(i)

    # Como la comprobación ocurre después de print, también se imprime el 5.
    if i == 5:
        break

    i += 1


# Ejemplo agregado: reinicia el contador para comparar el orden de las instrucciones.
i = 1

while i <= 10:
    # Ahora se comprueba primero; al llegar a 5, el ciclo termina sin imprimirlo.
    if i == 5:
        break

    print(i)
    i += 1
