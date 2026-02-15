#Validación de acceso:
#Solicita usuario, contraseña y rol (admin, editor, visitante). Verifica si las credenciales
#son válidas y muestra los permisos disponibles según el rol. Usa múltiples condicionales
#y lógica anidada.


#usuario: LEO1234 contraseña: 1234 
usuario= input ("usuartio: ")
contra= input("contraseña: ")
rol= input("Rol (admin, editor, visitante)").lower()
#ADMIN - admi 

if usuario == "LEO1234 " and contra == "1234":
    if rol == "admin":
        print("ACCESO TOTAL!!")
    elif rol == "editor":
        print("ACCESO A EDITOR")
    elif rol == "visitante":
        print("ACCESO DE VISITANTE")
    else: 
        print("Rol no válido")
else:
    print("Credenciales incorrectas")