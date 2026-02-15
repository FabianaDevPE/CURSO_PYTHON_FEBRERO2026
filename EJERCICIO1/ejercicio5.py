#Clasificación de productos: Pide nombre, precio y categoría (tecnología, alimentos, ropa). 
#Dependiendo de la categoría y precio, aplica diferentes tipos de impuestos y clasificaciones (lujo, básico, etc.).

nombre = input("Nombre del producto: ")
precio = float(input("Precio del producto: "))
categoria = input("Categoría (tecnologia / alimentos / ropa): ").lower()


# Tecnología → 18% impuesto
#Alimentos → 5% impuesto
#Ropa → 12% impuesto

if categoria == "Tecnología":
    impuesto = precio * 0.18
elif categoria == "Alimentos":
    impuesto = precio * 0.05
elif categoria == "Ropa":
    impuesto = precio * 0.12
else: 
    impuesto = 0
    print("categoría no válida")
    
#Precio > 300 → Lujo
#Precio ≤ 300 → Básico

if precio > 300: 
    clasificación = "LUJO"
else: 
    clasificación = "BÁSICO"
    
precio_final = precio + impuesto 

print("Producto: ", nombre)
print("Categoría: ", categoria)
print("Clasificación: ", clasificación)
print("Impuesto: ", impuesto)
print("Precio final: ", precio_final)