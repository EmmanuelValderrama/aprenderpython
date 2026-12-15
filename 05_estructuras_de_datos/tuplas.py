

#indice            0         1          2          3
tecnologias = ("Python", "Javascrip", "go", "python")
print(tecnologias)
print(tecnologias[1])

print(len(tecnologias))

print(type(tecnologias))

fruta = ("manzana") # si ponemos la coma al final, python no lo reconoce como tupla, lo reconoce como un string
print(type(fruta))

fruta = ("pera",) # si no ponemos la coma al final, python no lo reconoce como tupla, lo reconoce como un string
print(type(fruta))

tupla = ("manzana", True, 1)
print(tupla)

x, y, z = tupla
print(x)
print(y)
print(z)

tupla1 = (1,2,3)
tupla2 = (3,4,5)
tupla3 = tupla1 + tupla2
print(tupla3)

tupla = ("manzana", True, 1)
print(tupla * 2)

for item in tupla:
    print(item)

# como modificar una tupla
print("----------------------------------")
tuplasmd = ("python","javascript","go")
listacomodin = list(tuplasmd)
listacomodin.append("react js")
tuplaamodificar = tuple(listacomodin)
print(tuplaamodificar)