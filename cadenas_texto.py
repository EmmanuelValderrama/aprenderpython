"""Ejemplos de manipulación y normalización de cadenas de texto.

Demuestra cómo medir la longitud de una cadena, comprobar si contiene
otra subcadena, cambiar mayúsculas/minúsculas y eliminar espacios al
comienzo y al final.

Ejecutar:
    python texto.py

Salida esperada:
    10
    True
    True
    estoy aprendiendo python
    ESTOY APRENDIENDO PYTHON
    hola mundo
"""

# len() cuenta los caracteres de la cadena, incluidos espacios y signos.
palabra = "murcielago"
print(len(palabra))  # 10

variable = "Estoy aprendiendo python"

# `in` comprueba si una subcadena aparece dentro de otra.
# Devuelve True o False (valor booleano).
siEstaIncluida = "python" in variable
print(siEstaIncluida)  # True

# `not in` es lo contrario: True si la subcadena NO aparece.
# Nota: `siEstaIncluida` y `EstaIncluida` son variables distintas
# porque Python distingue mayúsculas de minúsculas.
EstaIncluida = "javascript" not in variable
print(EstaIncluida)  # True

# upper() y lower() devuelven una cadena NUEVA; no modifican `variable`.
mayuscula = variable.upper()
minuscula = variable.lower()

print(minuscula)  # estoy aprendiendo python
print(mayuscula)  # ESTOY APRENDIENDO PYTHON

# strip() quita los espacios (y saltos de línea) de los extremos.
# Los espacios internos se conservan y el original no cambia.
espacios = "   hola mundo   "
sinespacios = espacios.strip()
print(sinespacios)  # hola mundo
