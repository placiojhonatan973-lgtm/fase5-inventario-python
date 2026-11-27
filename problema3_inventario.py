def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


# Datos de ejemplo: código, nombre, stock actual y stock mínimo.
inventario = [
    ["A001", "Teclado", 8, 12],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 5, 5],
    ["A004", "Cable HDMI", 2, 8],
    ["A005", "Memoria USB", 0, 6]
]

print("INFORME DE REABASTECIMIENTO")
print("--------------------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)

    print(f"{nombre}: solicitar {cantidad} unidades.")