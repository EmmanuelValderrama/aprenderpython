"""Manipulación de cadenas: índices, slicing, reemplazo y división.

Los índices comienzan en cero y los límites de un segmento no incluyen
el índice final. Los espacios también forman parte del texto.

Ejecutar:
    python SlicingreplaceysplitparamanipularstringsenPython.py
"""

practica = "Esto es un texto"

print(practica[0])       # Primer carácter: E
print(practica[0:4])     # Segmento desde el índice 0 hasta antes del 4
print(practica[:7])      # Desde el inicio hasta antes del índice 7
print(practica[5:])      # Desde el índice 5 hasta el final

curso = "este curso de de java"
print(curso)

# replace() crea una cadena nueva; no modifica directamente `curso`.
print(curso.replace("java", "python"))
print(curso)

# split() divide el texto por el separador y devuelve una lista.
textodiv = curso.split(" ")
print(textodiv)

# Normalización de texto: lower() permite buscar sin distinguir mayúsculas.
texto2 = "EstE TEXTO eS un TeXto "
print("texto" in texto2)
print("texto" in texto2.lower())
