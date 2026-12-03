"""Ejemplo de un ciclo while que se detiene al llegar al valor 5."""

# El contador empieza en 1 y el ciclo se repite mientras no supere 10.
i = 1

while i <= 10:
    print(i)

    # break termina el ciclo inmediatamente cuando i vale 5.
    if i == 5:
        break

    # Aumenta el contador para avanzar en la siguiente repetición.
    i += 1
