"""Ejemplifica len(), búsquedas con in/not in, cambios de mayúsculas y strip()."""

palabra = "murcielago"
print(len(palabra))

variable = "Estoy aprendiendo python"

siEstaIncluida = "python" in variable
print(siEstaIncluida)

EstaIncluida = "javascript" not in variable
print(EstaIncluida)

mayuscula = variable.upper()
minuscula = variable.lower()

print(minuscula)
print(mayuscula)

espacios = "   hola mundo   "
sinespacios = espacios.strip()
print(sinespacios)
