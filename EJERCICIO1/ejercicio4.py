#Verificación de año bisiesto y edad legal: 
#Pide el año de nacimiento y determina si es bisiesto. 
#Luego calcula la edad del usuario y verifica si es mayor de edad (18+).

from datetime import datetime 

año = int(input("Ingresa tu año de nacimiento: "))

if año % 4 == 0:
    if año % 100 == 0:
        if año % 400 == 0:
            print("Es bisiesto")
        else:
            print("No es bisiesto")
else: 
    print("No es bisiesto")
 
 
año_actual = datetime.now().year
edad = año_actual - año

print("Tu edad es:", edad)

if edad >= 18:
    print("Eres mayor de edad")
else: 
    print("Eres menor de edad")