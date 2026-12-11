
# #             0          1           2
# frutas = ["manzana", "naranja", "Mandarina", "naranja"]

# print(frutas) 
# print(type(frutas))

# #print(frutas[0])  # manzana
# #print(frutas[1])  # naranja
# #print(frutas[2])  # Mandarina

# frutas[1] = "banana"  # Cambiamos el valor de la segunda posición.
# print(frutas[1])  # banana

# print(frutas) 


# lista = ["emmanuel",122,True]
# print(lista)
# print (type(lista))


# print(len(lista))  
# print(len(frutas))  

# print(frutas[:2])

# if "manzana" in frutas:
#     print("Sí, manzana está en la lista de frutas.")


vehiculos = ["auto","moto", "avion"]

#metodos
#append() Agrega un elemento al final de la lista.

vehiculos.append("barco")
print(vehiculos)

#insert() Inserta un elemento en la posición que le indiquemos.
vehiculos.insert(1,"bicicleta")
print(vehiculos)

# remove() Elimina el primer elemento de la lista que coincida con el valor que le indiquemos.
vehiculos.remove("moto")
print(vehiculos)

# pop() Elimina el elemento de la posición que le indiquemos y lo devuelve.
vehiculos.pop(1)
print(vehiculos)

#sort() Ordena los elementos de la lista de menor a mayor. en este caso alfabeticamente.
vehiculos.sort()
print(vehiculos)

#reverse() Invierte el orden de los elementos de la lista.
vehiculos.reverse()
print(vehiculos)

#unir listas
coleccion1 = [1,2,3]
coleccion2 = [4,5,6]


coleccion3 = coleccion1 + coleccion2
print(coleccion3)


coleccion1.extend(coleccion2)
print(coleccion1)