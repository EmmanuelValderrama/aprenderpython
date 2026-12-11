"""Compara el valor de dia con patrones usando match/case (Python 3.10 o superior)."""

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
