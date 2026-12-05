inventario = [
    [101, "Cuadernos", 5, 20],
    [102, "Lapices", 30, 15],
    [103, "Borradores", 4, 12],
    [104, "Carpetas", 8, 18],
    [105, "Marcadores", 25, 10]
]

def calcular_pedido(actual, minimo):
    if actual < minimo:
        return minimo - actual
    else:
        return 0

print("INFORME DE INVENTARIO")

for producto in inventario:
    cantidad = calcular_pedido(producto[2], producto[3])
    print(producto[1], "Cantidad a pedir:", cantidad)