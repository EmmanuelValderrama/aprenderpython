"""Ejemplo de la sentencia match/case, disponible desde Python 3.10.

Permite comparar un valor con varios patrones posibles. El caso `_` actúa
como alternativa predeterminada.

Ejecutar:
    python match.py
"""

dia = 4

match dia:
    case 1:
        print("Hoy es Lunes")
    case 2:
        print("Hoy es Martes")
    case 3:
        print("Hoy es Miércoles")
    case _:
        print("No coincide con ninguna de las anteriores opciones")
