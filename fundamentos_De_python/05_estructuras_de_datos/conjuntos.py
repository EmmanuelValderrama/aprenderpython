frutas = {"manzana","mango","mandarina","mango"}
print(frutas)
print(type(frutas))
print(len(frutas))

print("manzana" in frutas) 
print("pera" not in frutas)

frutas.add("pera")
print(frutas)
print(len(frutas))

frutasTropicales = ("piña","mango")
frutas.update(frutasTropicales)

frutas.remove("mango")
print(frutas)
frutas.discard("manzana")
print(frutas)
frutas.pop()
print(frutas)
frutas.clear()
print(frutas)

print("----------------------------------")

a = {"a","b","c"}
b = {"c","d","e"}

c = a.union(b)
print(c)

i = a.intersection(b)
print(i)

d = a.difference(b)
print(d)