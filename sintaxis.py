"""Ejemplos básicos de sintaxis y variables en Python.

Una variable es un nombre que apunta a un valor. En Python no se declara
el tipo: el tipo lo determina el valor asignado. Un mismo nombre puede
reutilizarse y pasar a apuntar a otro valor de otro tipo.

Los nombres distinguen mayúsculas de minúsculas: `nombre`, `Nombre` y
`NOMBRE` son tres variables diferentes.

Ejecutar:
    python sintaxis.py

Salida esperada:
    esta es una variable
    aca estoy escribiendo otra cosa
"""

# Asignación: el nombre `x` pasa a referirse a la cadena indicada.
x = "esta es una variable"
print(x)

# Reasignación: se descarta el valor anterior y `x` apunta a uno nuevo.
x = "aca estoy escribiendo otra cosa"
print(x)

# Sensibilidad a mayúsculas:
# `nombre`, `Nombre` y `NOMBRE` serían variables distintas. Escribir una
# en mayúsculas no modifica ni reemplaza a la que está en minúsculas.
