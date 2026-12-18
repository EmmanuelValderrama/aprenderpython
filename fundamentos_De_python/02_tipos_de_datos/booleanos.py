"""Comprueba tipos con isinstance() y compara esa función con type() is."""

x = 123
print(isinstance(x, int))

x = 123.5
print(isinstance(x, int))

print(isinstance(True, bool))
print(isinstance(True, int))

print(type(True) is int)
