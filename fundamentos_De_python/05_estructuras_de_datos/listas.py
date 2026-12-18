vehiculos = ["auto","moto", "avion"]

vehiculos.append("barco")
print(vehiculos)

vehiculos.insert(1,"bicicleta")
print(vehiculos)

vehiculos.remove("moto")
print(vehiculos)

vehiculos.pop(1)
print(vehiculos)

vehiculos.sort()
print(vehiculos)

vehiculos.reverse()
print(vehiculos)

coleccion1 = [1,2,3]
coleccion2 = [4,5,6]

coleccion3 = coleccion1 + coleccion2
print(coleccion3)

coleccion1.extend(coleccion2)
print(coleccion1)

uno = [1,2,3]
dos = [3,4,5]
tres = uno + dos
print(tres)