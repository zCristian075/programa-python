# --- Matriz del menú: [Nombre, Categoría, Precio Base] ---

menu = [
    ["Bandeja Paisa",   "Plato Fuerte", 32000],
    ["Limonada de Coco","Bebida",       12000],
    ["Sopa de Mondongo","Plato Fuerte", 28000],
    ["Brownie con Helado","Postre",     18000],
    ["Agua Mineral",    "Bebida",        5000],
    ["Churrasco",       "Plato Fuerte", 45000],
    ["Tiramisú",        "Postre",       22000],
    ["Jugo Natural",    "Bebida",        9000],
]

# --- Parámetros de la promoción ---

CATEGORIA_OBJETIVO = "Plato Fuerte"
UMBRAL_PRECIO      = 30000
DESCUENTO          = 0.15

# CALCULO 

def calcular_precio_final(nombre, categoria, precio_base,
                        categoria_objetivo, umbral, descuento):
    """
    Aplica un descuento si el producto pertenece a la categoría
    objetivo Y su precio base supera el umbral definido.
    De lo contrario, conserva el precio base.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
        aplicado = True
    else:
        precio_final = precio_base
        aplicado = False
    return precio_final, aplicado

# SALIDA 

print("=" * 65)
print(f"  MENÚ DEL RESTAURANTE  |  Promoción: {int(DESCUENTO*100)}% en "
    f"{CATEGORIA_OBJETIVO}s > ${UMBRAL_PRECIO:,}")
print("=" * 65)
print(f"{'Producto':<22} {'Categoría':<15} {'Precio Base':>12} {'Precio Final':>12}  {'Promo':>6}")
print("-" * 65)

for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final, aplicado = calcular_precio_final(
        nombre, categoria, precio_base,
        CATEGORIA_OBJETIVO, UMBRAL_PRECIO, DESCUENTO
    )
    tag = "✔ -15%" if aplicado else "—"
    print(f"{nombre:<22} {categoria:<15} ${precio_base:>10,} ${precio_final:>10,.0f}  {tag:>6}")

print("=" * 65)
