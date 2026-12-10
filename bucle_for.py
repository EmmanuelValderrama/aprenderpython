# Guardamos la palabra "Python" en una variable llamada palabra.
# Las comillas indican que se trata de una cadena de texto (str).
palabra = "Python"

# El bucle for recorre la cadena carácter por carácter.
# En cada repetición, la variable letra recibe el siguiente carácter:
# primero "P", después "y", "t", "h", "o" y finalmente "n".
for letra in palabra:
    # letra contiene el carácter de esta repetición.
    # print muestra ese carácter y pasa a una línea nueva.
    print(letra)

# Creamos una lista llamada frutas. Los corchetes [] delimitan la lista
# y las comas separan sus elementos, que son cadenas de texto.
frutas = ["Manzana", "Naranja", "Kiwi"]

# Este bucle recorre frutas en orden. En cada repetición, fruta toma
# el valor del elemento actual: primero "Manzana", después "Naranja"
# y, si el bucle continúa, "Kiwi".
for fruta in frutas:
    # Comparamos el valor actual de fruta con la cadena "Naranja".
    # == pregunta si ambos valores son iguales; no asigna un valor.
    if fruta == "Naranja":
        # break termina inmediatamente el bucle for que contiene este if.
        # Como se ejecuta antes del print de abajo, "Naranja" no se imprime.
        # El bucle tampoco llega al elemento "Kiwi".
        break

    # Esta línea está dentro del for, pero fuera del if.
    # Se ejecuta para cada fruta, salvo que break haya detenido el bucle.
    print(fruta)

# Salida completa del archivo:
# P
# y
# t
# h
# o
# n
# Manzana

# Recorremos nuevamente la lista frutas desde el principio.
for fruta in frutas:
    # Si la fruta actual es "Naranja", se cumple esta condición.
    if fruta == "Naranja":
        # continue salta el resto de esta repetición y pasa a la siguiente.
        # Por eso no se ejecuta print(fruta) para "Naranja".
        # A diferencia de break, continue no termina todo el bucle:
        # el recorrido sigue y llega a "Kiwi".
        continue

    # Se imprime la fruta actual cuando no se ha saltado con continue.
    print(fruta)

# En este segundo recorrido se imprime:
# Manzana
# Kiwi
