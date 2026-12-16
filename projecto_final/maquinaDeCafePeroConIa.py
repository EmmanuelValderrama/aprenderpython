# primero vamos a dar el "menu"
from pathlib import Path

print("----------------menu------------------")
# vamos a usar diccionarios para que cada elemento quede asociado a su precio
menu = {
    "cafe americano":5000,
    "capuchino":7000,
    "late frio":10000,
    #postres
    "rebanada de pastel":6500,
    "almohabana":1200,
    #comidas
    "empanada de carne":2000,
    "empanada de pollo":2500,

}

for producto, precio in menu.items():
    print(f"{producto}: ${precio}")

quequieres = input("¿Qué quieres comprar? ").lower()

print("el precio es ", menu[quequieres], "pesos (sin IVA), aceptas?")
aceptas = input()

if aceptas == "si":
    print("se esta generando su factura")

    try:
     with open(Path(__file__).parent / "factura.txt", "a", encoding="utf-8") as f:
         f.write("\n")
         f.write(f"El precio final más IVA es: {menu[quequieres] * 1.19} pesos\n")
    except OSError as error:
        print(f"No se pudo guardar la factura: {error}")

elif aceptas != "no":
    print("ok, no se compro nada")
else:
    print("tienes que poner si o no")
