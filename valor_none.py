"""Ejemplos del valor especial None y su tipo.

None representa la ausencia deliberada de un valor. No es lo mismo que 0,
False, una cadena vacía ("") ni una colección vacía ([]), aunque todos
ellos se evalúen como falsos en una condición.

Ejecutar:
    python none.py

Salida esperada:
    None
    <class 'NoneType'>
"""

# None es un valor único del lenguaje: solo existe un objeto None.
# Se usa para indicar "sin valor" o "todavía no hay resultado".
X = None

# print() muestra la palabra None (sin comillas).
print(X)

# type() devuelve la clase del valor; la de None es NoneType.
print(type(X))
