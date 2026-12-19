# x = lambda a : a + 10
# print(x(5))

# x = lambda a, b : a + b
# print(x(2,5))


def mifuncion(n):
    return lambda a: a * n


duplicador = mifuncion(2)
triplicador = mifuncion(3)


print(duplicador(10))
print(triplicador(10))
