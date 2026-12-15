# los conuntos no son ordenados, no tienen indices y no pueden tener duplicados
frutas = {"manzana","mango","mandarina","mango"} # no pueden tener duplicados
print(frutas)
print(type(frutas)) # class set
print(len(frutas)) #ignora los duplicados

print("manzana" in frutas) 
print("pera" not in frutas)

#agregar
#add
frutas.add("pera")
print(frutas)
print(len(frutas))

#update
frutasTropicales = ("piña","mango")
frutas.update(frutasTropicales) #agregar lsitas, tuplas y conujuntos

#eliminarlos
#remove
frutas.remove("mango") # si no existe el elemento, da error
print(frutas)
#En el `remove`, si ponemos un elemento que no existe, da error. En el `discard`, no pasa eso. 
#discard
frutas.discard("manzana") # si no existe el elemento, no da error
print(frutas)
# pop 
frutas.pop() # elimina un elemento aleatorio
print(frutas)
#clear
frutas.clear() # elimina todos los elementos
print(frutas)


# # si tratamos de agregar un elemento que ya existe, no lo agrega y no da error
# frutas.add("pera")
# print(frutas)
# print(len(frutas)) # no agrega duplicados



# conjuntos = {"python", 156, True}
# print(conjuntos)
# print(type(conjuntos))

# for item in conjuntos:
#     print(item)

print("----------------------------------")

# esto es igual que los conjuntos, pero con llaves

a = {"a","b","c"}
b = {"c","d","e"}

c = a.union(b) # une los conjuntos
print(c) # no se repiten los elementos y no estan ordenados

i = a.intersection(b) # elementos que se repiten en ambos conjuntos
print(i)

d = a.difference(b) # elementos que estan en a pero no en b
print(d)