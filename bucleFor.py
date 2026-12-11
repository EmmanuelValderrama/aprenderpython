"""Recorre la cadena «python» con un ciclo for e imprime cada carácter."""

palabra = "python"
for letra in palabra:
    print(letra)



listaFrutas = ["manzana", "naranja", "kiwi"]
for fruta in listaFrutas:
    if fruta == "naranja": #se corta sin incluir la naranja
        break
    print(fruta)




for fruta in listaFrutas:
    if fruta == "naranja": # se omite la naranja y sigue con el resto de la lista
        continue
    print(fruta)
else:
    print("No hay más frutas en la lista.")


print("------------------------------------")

#range
#for i in range(10):
#    print(i)



#for i in range(3, 5):
#    print(i)



# range(inicio, fin, paso) genera una secuencia: incluye 0, avanza de 2 en 2
# y se detiene antes de llegar a 10. Por eso imprime 0, 2, 4, 6 y 8.
for i in range(0, 10, 2):
    print(i)
