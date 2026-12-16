try:
    numero = 10/0
except ZeroDivisionError:
    print("no se puede dividir por cero")

# numero = 10/0 da un error

try:
    raise NameError("La variable x no ha sido definida")
except NameError:
    print("No ha sido definida")
finally:
    print("esto sera siendo ejecuta siendo exictoso o no el bloque")