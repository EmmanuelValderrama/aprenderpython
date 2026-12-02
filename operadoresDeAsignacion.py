x = 5

x = x + 3  
print(x)  
#es lo mismo 
y = 5
y += 3
print(y)


x = x - 3  
print(x)  
#es lo mismo 
y -= 3
print(y)
# y asi con todos los operadores


# multiplicacion
x = x * 3
print(x)
#es lo mismo
y *= 3
print(y)


# division entera
x = x // 2
print(x)
#es lo mismo
y //= 2
print(y)


# modulo o resto
x = x % 4
print(x)
#es lo mismo
y %= 4
print(y)


# potencia
x = x ** 2
print(x)
#es lo mismo
y **= 2
print(y)


# division
x = x / 3
print(x)
#es lo mismo
y /= 3
print(y)


# division entera
x = x // 3
print(x)
#es lo mismo
y //= 3
print(y)    


#walrus operator (asigna y usa el valor en la misma expresion)
x = 10
print(x)
#es lo mismo
print(y := 10)

    #ejemplo en una condicion
x = x + 5
if x > 10:
    print(x)
#es lo mismo
if (y := y + 5) > 10:
    print(y)
