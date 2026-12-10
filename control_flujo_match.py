"""Ejemplo de la sentencia match/case, disponible desde Python 3.10.

Permite comparar un valor con varios patrones posibles. Se ejecuta el
primer `case` que coincida. El patrón `_` actúa como alternativa
predeterminada y debe ir al final.

Ejecutar:
    python match.py

Salida esperada:
    No coincide con ninguna de las anteriores opciones
"""

dia = 4

match dia:
    case 1:
        print("Hoy es Lunes")
    case 2:
        print("Hoy es Martes")
    case 3:
        print("Hoy es Miércoles")
    # `_` coincide con cualquier valor que no haya coincidido antes.
    case _:
        print("No coincide con ninguna de las anteriores opciones")
