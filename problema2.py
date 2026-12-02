# ==============================================================================
# Nombre del estudiante: Cristian Camilo García Mazo
# Grupo: 213022_714
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación - Fase 5
# Problema Seleccionado: Problema 2 - Menú del Restaurante y Promoción
# Código Fuente: Autoría propia
# ==============================================================================

#se crea la matriz de menu, con los tres datos: producto, categoria y precio
menu = [
        ["Carne Asada", "Carnes", 15000],
        ["Pescado", "Carnes", 20000],
        ["Pechuga a la plancha", "Carnes", 13000],
        ["Sopa de arroz", "Sopas", 10000],
        ["Mondongo", "Sopas", 15000],
        ["Hamburguesa", "Comidas rapidas", 12000],
        ["Perro caliente", "Comidas rapidas", 9000]
    ]

#se definen las variables para aplicar el descuento y el porcentaje de descuento
categoria_objetivo = "Carnes"
umbral = 14000
descuento = 0.15
 
#La función precio_final verifica si un producto cumple dos condiciones (categoria_objetivo y umbral) y si es así aplica el descuento   
def precio_final(producto):
    if producto[1] == categoria_objetivo and producto[2] > umbral:
        porcentaje = producto[2] * descuento
        return producto[2] - porcentaje
    else:
        return producto[2]
    
print(f'\n{"-"*16} Bienvenidos al restaurante del sabor {"-"*16}')
print("-"*70)

#recorre toda la matriz de menu, y se utiliza la función precio_final para determinar si un producto aplica para descuento
#se muestra el producto, precio base y precio con descuento, si aplica
for item in menu:
    precio_a_pagar = precio_final(item)
    print(f'Producto: {item[0]} - Precio base: {item[2]:,} - Precio final: {precio_a_pagar:,.0f}')
    print("-"*70)       