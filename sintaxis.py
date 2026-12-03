"""Ejemplos básicos de sintaxis y variables en Python.

Este archivo muestra que una variable puede almacenar texto y que su valor
puede modificarse. También demuestra que los nombres distinguen mayúsculas
de minúsculas.

Ejecutar:
    python sintaxis.py

Salida esperada:
    esta es una variable
    aca estoy escribiendo otra cosa
"""

# Una variable guarda un valor que se puede consultar posteriormente.
x = "esta es una variable"
print(x)

# Python permite reutilizar el nombre y reemplazar el valor anterior.
x = "aca estoy escribiendo otra cosa"
print(x)

# Ejemplo de sensibilidad a mayúsculas:
# Las variables `nombre`, `Nombre` y `NOMBRE` serían nombres diferentes.
# Una variable escrita con mayúsculas no reemplaza automáticamente una
# variable escrita con minúsculas.
