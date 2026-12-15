"""Muestra índices y slicing, reemplazo con replace(), división con split() y búsqueda sin distinguir mayúsculas."""

practica = "Esto es un texto"

print(practica[0])

print(practica[0:4])

print(practica[:7])

print(practica[5:])

curso = "este curso de de java"
print(curso)

print(curso.replace("java", "python"))
print(curso)

textodiv = curso.split(" ")
print(textodiv)

texto2 = "EstE TEXTO eS un TeXto "
print("texto" in texto2)

print("texto" in texto2.lower())
