"""
Ejemplos de uso del bucle `for` en Python.

Este script demuestra:
1. Iteración sobre cadenas de texto (recorrido carácter a carácter).
2. Iteración sobre listas.
3. Control de flujo en bucles usando `break` (para detener el bucle)
   y `continue` (para saltar la iteración actual).
"""

palabra = "Python"

for letra in palabra:
    print(letra)
frutas = ["Manzana", "Naranja", "Kiwi"]

for fruta in frutas:
    if fruta == "Naranja":
        break
    print(fruta)
for fruta in frutas:
    if fruta == "Naranja":
        continue
    print(fruta)
