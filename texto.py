"""Ejemplos de manipulación y normalización de cadenas de texto.

Demuestra longitud, pertenencia, conversión de mayúsculas/minúsculas
(eliminación de espacios al comienzo y al final.

Ejecutar:
    python texto.py
"""

# len() devuelve la cantidad de caracteres de una cadena.
palabra = "murcielago"
print(len(palabra))

variable = "Estoy aprendiendo python"

# Los operadores `in` y `not in` buscan una subcadena y devuelven booleanos.
siEstaIncluida = "python" in variable
EstaIncluida = "javascript" not in variable
print(siEstaIncluida)
print(EstaIncluida)

# upper() convierte el texto a mayúsculas y lower() a minúsculas.
mayuscula = variable.upper()
minuscula = variable.lower()

print(minuscula)
print(mayuscula)

# strip() elimina los espacios iniciales y finales; no modifica el original.
espacios = "   hola mundo   "
sinespacios = espacios.strip()
print(sinespacios)
