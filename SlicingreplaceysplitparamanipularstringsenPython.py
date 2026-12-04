"""Manipulación de cadenas: índices, slicing, reemplazo y división.

Los índices comienzan en cero. Un segmento `[inicio:fin]` incluye el
índice `inicio` y excluye el índice `fin`. Si se omite `inicio` se toma
desde el principio, y si se omite `fin` se llega hasta el final.

replace() devuelve una cadena nueva con las apariciones reemplazadas,
split() divide el texto en una lista y lower() permite comparar sin
distinguir mayúsculas de minúsculas.

Ejecutar:
    python SlicingreplaceysplitparamanipularstringsenPython.py

Salida esperada:
    E
    Esto
    Esto es
    es un texto
    este curso de de java
    este curso de de python
    este curso de de java
    ['este', 'curso', 'de', 'de', 'java']
    False
    True
"""

practica = "Esto es un texto"

# Índices:        0123456789...
# [0] obtiene el primer carácter.
print(practica[0])       # E

# [0:4] toma los índices 0, 1, 2 y 3 (el 4 no se incluye).
print(practica[0:4])     # Esto

# [:7] equivale a [0:7].
print(practica[:7])      # Esto es

# [5:] va desde el índice 5 hasta el final.
print(practica[5:])      # es un texto

curso = "este curso de de java"
print(curso)

# replace() no modifica `curso`: devuelve una cadena nueva.
print(curso.replace("java", "python"))
print(curso)  # sigue siendo la original

# split(" ") corta por cada espacio y devuelve una lista de palabras.
textodiv = curso.split(" ")
print(textodiv)

# Comparación sensible a mayúsculas: "texto" no aparece tal cual porque
# en la cadena original está como "TEXTO" y "TeXto".
texto2 = "EstE TEXTO eS un TeXto "
print("texto" in texto2)          # False

# lower() normaliza todo a minúsculas antes de buscar.
print("texto" in texto2.lower())  # True
