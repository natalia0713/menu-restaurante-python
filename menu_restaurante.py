#Nombre: Brigith Natalia Suarez Silva 
#Grupo: 586
#Programa: Ingenieria en sistemas 
#fuente autoria: Autoria propia 
# MATRIZ DEL MENÚ
menu = [
    ["Hamburguesa", "Comida", 25000],
    ["Gaseosa", "Bebida", 5000],
    ["Pizza", "Comida", 30000],
    ["Café", "Bebida", 7000],
    ["Ensalada", "Comida", 18000],
    ["Helado", "Postre", 12000]
]

# VARIABLES DE PROMOCIÓN
categoria_objetivo = "Comida"
umbral = 20000
descuento = 0.15

# FUNCIÓN PARA CALCULAR PRECIO FINAL
def calcular_precio_final(categoria, precio):
    
    if categoria == categoria_objetivo and precio > umbral:
        precio_final = precio - (precio * descuento)
    else:
        precio_final = precio

    return precio_final


# MOSTRAR RESULTADOS
print("----- MENÚ DEL RESTAURANTE -----\n")

for producto in menu:
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base:", precio_base)
    print("Precio Final:", precio_final)
    print("-----------------------------")