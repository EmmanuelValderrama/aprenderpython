"""Compara asignaciones compuestas con operaciones explícitas y muestra el operador walrus (:=)."""

x = 5
x = x + 3
print(x)

y = 5
y += 3
print(y)

x = x - 3
print(x)
y -= 3
print(y)

x = x * 3
print(x)
y *= 3
print(y)

x = x // 2
print(x)
y //= 2
print(y)

x = x % 4
print(x)
y %= 4
print(y)

x = x ** 2
print(x)
y **= 2
print(y)

x = x / 3
print(x)
y /= 3
print(y)

print(y := 10)

if (y := y + 5) > 10:
    print(y)
