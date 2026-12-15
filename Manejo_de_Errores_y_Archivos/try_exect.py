try:
    numero = 10/0
except ZeroDivisionError:
    print("no se puede dividir por cero")

# numero = 10/0 da un error

try:
    print(x) #esta variable no ha sido definida
except:
    print("na ha sido definida")
finally:
    print("esto sera siendo ejecuta siendo exictoso o no el bloque")