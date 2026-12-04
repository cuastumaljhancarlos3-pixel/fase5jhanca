
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Reabastecimiento de inventario
# Estudiante: Jhan Carlos Cuastumal Damel
# Código fuente: autoría propia

COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


def crear_inventario():
  
    inventario = [
        ["A001", "Teclado mecánico", 12, 20],
        ["A002", "Mouse inalámbrico", 30, 15],
        ["A003", "Monitor 24 pulgadas", 4, 10],
        ["A004", "Cable HDMI", 25, 25],
        ["A005", "Memoria USB 64GB", 7, 30],
        ["A006", "Disco duro externo", 2, 8],
    ]
    return inventario


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
   
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_inventario(inventario):
    
    print("=" * 62)
    print("                  INVENTARIO ACTUAL")
    print("=" * 62)
    print(f"{'Código':<8}{'Artículo':<24}{'Stock actual':>14}{'Stock mínimo':>14}")
    print("-" * 62)
    for fila in inventario:
        print(f"{fila[COL_CODIGO]:<8}{fila[COL_NOMBRE]:<24}"
              f"{fila[COL_STOCK_ACTUAL]:>14}{fila[COL_STOCK_MINIMO]:>14}")
    print("=" * 62)


def generar_reporte_reposicion(inventario):
   
    print()
    print("=" * 62)
    print("            REPORTE DE REABASTECIMIENTO")
    print("=" * 62)
    print(f"{'Artículo':<30}{'Cantidad a pedir':>20}")
    print("-" * 62)

    articulos_a_reabastecer = 0
    for fila in inventario:
        nombre = fila[COL_NOMBRE]
        cantidad = calcular_cantidad_a_pedir(fila[COL_STOCK_ACTUAL],
                                             fila[COL_STOCK_MINIMO])
        print(f"{nombre:<30}{cantidad:>20}")
        if cantidad > 0:
            articulos_a_reabastecer += 1

    print("=" * 62)
    return articulos_a_reabastecer


def main():
    inventario = crear_inventario()
    mostrar_inventario(inventario)
    total = generar_reporte_reposicion(inventario)
    print(f"Artículos que necesitan reabastecimiento: {total} "
          f"de {len(inventario)}")


if __name__ == "__main__":
    main()