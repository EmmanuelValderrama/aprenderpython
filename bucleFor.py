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