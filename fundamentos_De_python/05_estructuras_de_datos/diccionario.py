

auto = {
    "marca": "Renault",
    "modelo": "Kardian",
    "año": 2027
}
print(auto)
print(auto["marca"])
print(auto.get("modelo"))

print(auto.keys())
print(auto.values())

if "marca" in auto:
    print("La marca del auto es:", auto.get("marca"))
else :
    print("La marca del auto no está definida.")

#modificar un diccionario
auto["año"] = 2025
print(auto)

auto["color"] = "gris"
print(auto)

auto.update({"año":2022})
auto.update({"puertas":4})
# es lo mismo que auto.update({"año":2022,"puertas":4})
print (auto)

# #eliminar elemenotos de un diccionario
# auto.pop("puertas")
# print(auto)

# auto.popitem() # elimina el último elemento agregado
# print(auto)

# auto.clear() # elimina todos los elementos del diccionario
# print(auto)

for k in auto:
    print(k)
print("----------------------------------")
for v in auto.values():
    print(v)
print("----------------------------------")
for k,v in auto.items():
    print(k,v)


# diccionario anidado
familia = {
    "hijo1" : {
        "nombre":"pedro",
        "edad":10
            },
    "hijo2" : {
        "nombre":"maria",
        "edad":8
            },
    "hijo3" : {
        "nombre":"juan",
        "edad":5
            },
}

print(familia)
print(familia["hijo2"])