# Estudiante: Juan David Alvarado Coral
# Grupo: 592
# Programa: Ingeniería Multimedia
# Centro: CCAV Pasto
# Curso: Fundamentos de Programación (213022) - Fase 5 POA
# Problema 3: Control y reabastecimiento de inventario


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Determina la cantidad exacta a pedir según el stock actual y el mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_inventario(matriz_inventario):
    """Recorre la matriz de inventario e imprime el reporte de reabastecimiento."""
    print("=" * 55)
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)
    print(f"{'Artículo':<30} | {'Cantidad a pedir':>18}")
    print("-" * 55)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:>18} unidades")

    print("=" * 55)


def main():
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Inalámbrico", 25, 15],
        ["ART-003", "Monitor LED 24 pulgadas", 5, 10],
        ["ART-004", "Cable HDMI 2.0", 30, 30],
        ["ART-005", "Memoria USB 64GB", 8, 25],
        ["ART-006", "Audífonos con Micrófono", 14, 12],
    ]

    generar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()
