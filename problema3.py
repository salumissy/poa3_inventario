# -*- coding: utf-8 -*-
"""
Fundamentos de Programación - Código 213022
Fase 5 - Evaluación Final POA
Problema 3: Control de inventario (reabastecimiento)
Autora: Sara Luz Tejada Chima
"""

# ----------------------------------------------------------------------
# Datos iniciales: matriz de inventario (6 artículos)
# Formato por fila: [Código, Nombre, Stock actual, Stock mínimo requerido]
# ----------------------------------------------------------------------
inventario = [
    ["A001", "Teclado",       4, 10],
    ["A002", "Mouse",        15, 12],
    ["A003", "Monitor",       2,  5],
    ["A004", "Cable HDMI",   20, 20],
    ["A005", "Impresora",     1,  3],
    ["A006", "Memoria USB",   8, 15],
]

# ----------------------------------------------------------------------
# Módulo: calcula la cantidad exacta a pedir de un artículo
# ----------------------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad a pedir según el stock actual y el mínimo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad

# ----------------------------------------------------------------------
# Procedimiento: recorre la matriz y muestra el informe
# ----------------------------------------------------------------------
def mostrar_informe(matriz):
    print("=" * 52)
    print("   INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("   Elaborado por: Sara Luz Tejada Chima")
    print("=" * 52)
    print(f"{'Artículo':<20}{'Stock':>8}{'Mínimo':>8}{'A pedir':>10}")
    print("-" * 52)

    total_a_pedir = 0
    articulos_a_reabastecer = 0

    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{stock_actual:>8}{stock_minimo:>8}{cantidad:>10}")

        total_a_pedir = total_a_pedir + cantidad
        if cantidad > 0:
            articulos_a_reabastecer = articulos_a_reabastecer + 1

    print("-" * 52)
    print(f"Artículos que requieren reabastecimiento: {articulos_a_reabastecer}")
    print(f"Total de unidades a solicitar: {total_a_pedir}")

# ----------------------------------------------------------------------
# Programa principal
# ----------------------------------------------------------------------
mostrar_informe(inventario)
