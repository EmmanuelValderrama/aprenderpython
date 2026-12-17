"""Compara dos ciclos while que terminan con break al llegar a 5; cambia si el 5 se imprime."""

i = 1
while i <= 10:
    print(i)
    if i == 5:
        break
    i += 1
i = 1
while i <= 10:
    if i == 5:
        break
    print(i)
    i += 1



i = 1
while i < 10:
    print(i)
    i += 1 #  i += 1 es una forma abreviada de decir i = i + 1
    