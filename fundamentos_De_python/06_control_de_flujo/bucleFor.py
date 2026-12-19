"""Recorre la cadena «python» con un ciclo for e imprime cada carácter."""

palabra = "python"
for letra in palabra:
    print(letra)


listaFrutas = ["manzana", "naranja", "kiwi"]
adjetivos = ["rica", "saludable"]

# Para unir listas, usa + para crear una lista nueva; extend() agrega los
# elementos de la segunda lista a la primera: todas_las_frutas = listaFrutas + adjetivos
# También: listaFrutas.extend(adjetivos)

# El ciclo externo toma un adjetivo por turno.
for adjetivo in adjetivos:
    # Para cada adjetivo, el ciclo interno recorre todas las frutas.
    # Así se imprime cada combinación de fruta y adjetivo.
    for fruto in listaFrutas:
        print(fruto, adjetivo)


for fruta in listaFrutas:
    if fruta == "naranja":  # Se corta sin incluir la naranja.
        break
    print(fruta)


# for fruta in listaFrutas:
#     if fruta == "naranja":  # Se omite la naranja y sigue con el resto de la lista.
#         continue
#     print(fruta)
# else:
#     print("No hay más frutas en la lista.")


print("------------------------------------")

# Ejemplos con range.
for i in range(10):
    print(i)


for i in range(3, 5):
    print(i)


# range(inicio, fin, paso) genera una secuencia: incluye 0, avanza de 2 en 2
# y se detiene antes de llegar a 10. Por eso imprime 0, 2, 4, 6 y 8.
for i in range(0, 10, 2):
    print(i)

for i in range(10):
    pass


# Ejemplo ejecutable: unir dos listas con + crea una lista nueva.
lista1 = ["manzana", "naranja"]
lista2 = ["kiwi", "pera"]
listaUnida = lista1 + lista2
print("Listas unidas:", listaUnida)
