# ==============================================================================
# Nombre del estudiante: Julian David Guzman Reyes
# Grupo: 213022B_2204
# Programa: Ingenieria Multimedia
# Codigo Fuente: Solucion Problema 2 - Fase 5 (Evaluacion Final POA)
# ==============================================================================
# Problema 2: Gestion de Promociones en Menu de Restaurante
# ==============================================================================

# 1. Reglas de negocio (Constantes globales)
CATEGORIA_OBJETIVO = "Platos Fuertes"
UMBRAL_PRECIO = 25000.0
DESCUENTO = 0.15  # 15% de descuento

# 2. Matriz con al menos 6 productos [Nombre del producto, Categoria, Precio base]
MENU_RESTAURANTE = [
    ["Hamburguesa Gourmet", "Platos Fuertes", 28000.0],
    ["Pizza Personal", "Platos Fuertes", 22000.0],
    ["Lomo al Trapo", "Platos Fuertes", 35000.0],
    ["Ensalada Cesar", "Entradas", 18000.0],
    ["Jugo Natural", "Bebidas", 8000.0],
    ["Tiramisu", "Postres", 15000.0]
]

def calcular_precio_final(categoria: str, precio_base: float) -> float:
    """
    Calcula el precio final de un producto.
    Aplica 15% de descuento si cumple la categoría objetivo y excede el umbral de precio.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1.0 - DESCUENTO)
    return precio_base

def mostrar_informe_promociones(menu: list) -> None:
    """
    Recorre la matriz del menú e imprime el informe formal con los precios finales.
    """
    print("==================================================================================")
    print("                    INFORME DE PROMOCIONES - RESTAURANTE                          ")
    print("==================================================================================")
    
    for producto in menu:
        nombre = producto[0]
        cat = producto[1]
        precio_base = producto[2]
        
        precio_final = calcular_precio_final(cat, precio_base)
        aplica_promo = "Sí (-15%)" if precio_final < precio_base else "No"
        
        print(f"Producto: {nombre:<20} | Cat: {cat:<14} | Base: ${precio_base:>9,.2f} | Final: ${precio_final:>9,.2f} | Promo: {aplica_promo}")
        
    print("==================================================================================")

if __name__ == "__main__":
    mostrar_informe_promociones(MENU_RESTAURANTE)
