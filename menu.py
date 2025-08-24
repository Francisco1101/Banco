
from pyton.proyectos.Banco.LSE import LSE
# libreria para repositorio
import re

NOMBRE_ARCHIVO = "datos_cuentas.pkl"
lista = LSE.cargar_desde_archivo(NOMBRE_ARCHIVO)


#Validamos la clave
def validar_contraseña(contraseña):
    if len(contraseña) < 8 or len(contraseña) > 10:
        return False
    if not re.search(r'[A-Za-z0-9]', contraseña):
        return False
  
    return True

def MenuAdmin():
    while True: # Interfaz del menu
        print("\n--- Menú Admin ---")
        print("1. Agregar Cuenta")
        print("2. Buscar Cuenta")
        print("3. Actualizar contraseña")
        print("4. Depositar dinero de una cuenta")
        print("5. Retirar dinero de una cuenta")
        print("6. Eliminar Cuenta")
        print("7. Ver contenido de las Cuentas")
        print("8. Ver Cantidad de Cuentas")
        print("9. Salir")
        
        opcion = input("Elige una opción: ")

        if opcion == "1": # Agregar cuenta
            while True:
                while True:
                    try:
                        cedula = int(input("Ingrese cédula: "))
                        break
                    except ValueError:
                        print("ERROR. debe ser un numero entero")
                        
                nodo = lista.buscar(cedula)
                if nodo:
                    print("La cédula ya existe")
                    
                else:
                    break
                    
                    
            nombre = input("Ingrese nombre: ")
            
            while True:
                contraseña = input("Ingresa la contraseña: ")
                if validar_contraseña(contraseña):
                    print("Contraseña creada con ÉXITO.")
                    break
                else:
                    print("La contraseña debe tener:")
                    print("- Una mayúscula")
                    print("- Una minúscula")
                    print("- Un número [0-9]")
                    print("- Un carácter especial (@ * # / =)")
                    print("- Longitud entre 8 y 10 caracteres")
                
            while True:
                try:
                    saldo = float(input("Ingrese  el saldo: "))
                    break
                except ValueError:
                    print("ERROR. Debe ser un numero entero")
            lista.agregar(cedula, nombre, saldo, contraseña)
            print("Cuenta creada con exito")
        
        elif opcion == "2": #Buscar cuenta
            while True:
                try:
                    cedula = int(input("Ingrese la cédula a buscar: "))
                    break
                except ValueError:
                    print("ERROR. Debe ser un numero entero")
            nodo = lista.buscar(cedula)
            if nodo:
                print(f"Encontrado: {nodo.nombre}, Cédula: {nodo.cedula}, Saldo: {nodo.saldo}BS,  Contraseña: {nodo.contraseña} ")
            else:
                print("Cuenta no encontrada") 
        
        elif opcion == "3": # Actualizar cuenta
            while True:
                try:
                    cedula = int(input("Ingrese la cédula de la cuenta a actualizar: "))
                    break
                except ValueError:
                    print("ERROR. debe ser un numero entero")
            while True:
                nuevo_contraseña = input("Ingresa la contraseña: ")
                if validar_contraseña(nuevo_contraseña):
                    print("Contraseña creada con ÉXITO.")
                    break
                else:
                    print("La contraseña debe tener:")
                    print("- Una mayúscula")
                    print("- Una minúscula")
                    print("- Un número [0-9]")
                    print("- Un carácter especial (@ * # / =)")
                    print("- Longitud entre 8 y 10 caracteres")

                
            if lista.actualizar(cedula, nuevo_contraseña):
                print("contrseña actualizado.")
            else:
                print("Cuenta no encontrado.")
        
                
        elif opcion == "4": #depositar cuenta
            while True:
                try:  
                    cedula = int(input("Ingresa la cédula de la cuenta a depositar: "))
                    break
                except ValueError:
                    print("debe ser un numero entero")
            
            nodo = lista.buscar(cedula)
            if nodo:
                try:
                    dinero = float(input("Ingresa cuánto deseas depositar: "))
                    if dinero > 0:
                        nodo.saldo += dinero
                        print(f"Se depositó {dinero} Bs con éxito. Nuevo saldo: {nodo.saldo} Bs")
                    else:
                        print("No puedes depositar una cantidad menor o igual a 0.")
                except ValueError:
                    print("ERROR. Debe ser un número.")
            else:
                print("Cuenta no encontrada.")

        elif opcion == "5": #Retirar dinero
            while True:  
                try:  
                    cedula = int(input("Ingresa la cédula de la cuenta a retirar: "))
                    break
                except ValueError:
                    print("Debe ser un numero entero")
            nodo = lista.buscar(cedula) 
            if nodo:
                try:
                    dinero = float(input("Ingresa cuánto deseas retirar: "))
                    if dinero > 0:
                        if nodo.saldo >= dinero:
                            nodo.saldo -= dinero
                            print(f"Se retiraron {dinero} Bs con éxito. Nuevo saldo: {nodo.saldo} Bs")
                        else:
                            print("Saldo insuficiente para realizar el retiro.")
                    else:
                        print("No puedes retirar una cantidad menor o igual a 0.")
                except ValueError:
                    print("ERROR. Debe ser un número.")
            else:
                print("Cuenta no encontrada.")

            
        elif opcion == "6": #Elimar cuenta
            while True:
                try:
                    cedula = int(input("Ingrese la cédula de la cuenta a eliminar: "))
                    break
                except ValueError:
                    print("ERROR. debe ser un numero")
            if lista.eliminar(cedula):
                print("Cuenta eliminada.")
            else:
                print("Cuenta no encontrado.")
        
        elif opcion == "7": #Mostrar cuentas
            print("\n--- Lista de cuentas ---")
            lista.verContenidoAdmin()
        
        elif opcion == "8": #mostrar cantidad cuenta
            print(f"Hay {lista.obtenerTamaño()} Cuentas")
        
        elif opcion == "9": #Salir
            print("Saliendo del programa.")
            break
        
        else:
            print("Opción inválida. Intente de nuevo.")


def MenuUsuario(nodo):
    while True: #interfaz Cuenta
        print("\n--- Tu Cuenta ---")
        print(f"Nombre: {nodo.nombre}")
        print(f"Cédula: {nodo.cedula}")
        print(f"Saldo: {nodo.saldo}Bs")
        print("\n1. Depositar\n2. Retirar\n3. Transferir\n4. Salir")
        
        opcion = input("Elige una opción: ")
        
        if opcion == "1": #Depositar
            try:
                monto = float(input("¿Cuánto deseas depositar?: "))
                if monto > 0:
                    nodo.saldo += monto
                    print(f"Depósito exitoso. Nuevo saldo: {nodo.saldo} Bs")
                else:
                    print("El monto debe ser mayor que 0.")
            except ValueError:
                print("Debe ingresar un número válido.")
        
        elif opcion == "2": #Retirar
            try:
                monto = float(input("¿Cuánto deseas retirar?: "))
                if monto > 0:
                    if nodo.saldo >= monto:
                        nodo.saldo -= monto
                        print(f"Retiro exitoso. Nuevo saldo: {nodo.saldo} Bs")
                    else:
                        print("Saldo insuficiente.")
                else:
                    print("El monto debe ser mayor que 0.")
            except ValueError:
                print("Debe ingresar un número válido.")

        elif opcion == "3": #transferir
            while True:
                try: 
                    cedula_destino = int(input("Ingresa la cédula de la cuenta de destino: "))
                    break
                except ValueError:
                    print("ERROR. Debe ser un numero entero")
            nodo_destino = lista.buscar(cedula_destino)

            if nodo_destino:
                if nodo.cedula == nodo_destino.cedula:
                    print("No puedes transferirte dinero a ti mismo.")
                else:
                    try:
                        monto = float(input("¿Cuánto deseas transferir?: "))
                        if monto > 0:
                            if nodo.saldo >= monto:
                                nodo.saldo -= monto
                                nodo_destino.saldo += monto
                                print(f"Transferencia exitosa. Tu nuevo saldo: {nodo.saldo} Bs")
                            else:
                                print("Saldo insuficiente para realizar la transferencia.")
                        else:
                            print("El monto debe ser mayor que 0.")
                    except ValueError:
                        print("Debe ingresar un número válido.")
            else:
                print("La cuenta de destino no fue encontrada.")
        
        elif opcion == "4": #salir
            print("Saliendo de tu cuenta...")
            break
        else:
            print("Opción inválida.")



def MenuIngresar():

    while True: #Interfaz de ingreso de datos
        print("\n--- Menú de ingreso ---")
        print("1. Crear cuenta")
        print("2. Iniciar sesión")
        print("3. Ingresar como admin")
        print("4. Salir")
        
        opcion = input("Elige una opción: ")
        
        if opcion == "1": #crear cuenta
            while True:
                try:
                    cedula = int(input("Ingrese cédula: "))
                    break
                except ValueError:
                    print("ERROR. debe ser un numero entero")
                    
            nombre = input("Ingrese nombre: ")
            
            while True:
                contraseña = input("Ingresa la contraseña: ")
                if validar_contraseña(contraseña):
                    print("Contraseña creada con ÉXITO.")
                    break
                else:
                    print("La contraseña debe tener:")
                    print("- Una mayúscula")
                    print("- Una minúscula")
                    print("- Un número [0-9]")
                    print("- Un carácter especial (@ * # / =)")
                    print("- Longitud entre 8 y 10 caracteres")
                
            while True:
                try:
                    saldo = float(input("Ingrese  el saldo: "))
                    break
                except ValueError:
                    print("ERROR. Debe ser un numero ")
            lista.agregar(cedula, nombre, saldo, contraseña)
            print("Cuenta creada con exito")
            
        elif opcion == "2": #iniciar sesión
            print("---Inicia Sesión---")
            try:
                cedula = int(input("\nIngresa la cédula de tu cuenta: "))
                break
                
            except ValueError:
                print("ERROR. la cedula debe ser un numero entero")
            
            nodo = lista.buscar(cedula)
            if nodo:
                intento_totales = 3
                for i in range(intento_totales):
                    in_contraseña = input("Ingresa la contraseña de tu cuenta: ")
                    if in_contraseña == nodo.contraseña:
                        print("Inicio de sesión exitoso")
                        MenuUsuario(nodo)  
                        break
                    else:
                        intentos_restantes = intento_totales - i - 1
                        print(f"Contraseña inválida. Te quedan {intentos_restantes} intento(s).")
                else:
                    print("Has fallado todos los intentos. Acceso denegado.")
            else:
                print("Cuenta no encontrada.")

            
        elif opcion == "3": #Ingresar com admin
            contraseña_admin = "Admin1234"
            intento_totales = 3
            for i in range (intento_totales):

                in_contraseña_admn = input("\nIngresa la contraseña del admin: ")
                if in_contraseña_admn == contraseña_admin:
                    MenuAdmin()
                    break

                else:
                    print(f"Contraseña Invalida te queda {intento_totales - i - 1 } intentos")
                    
        elif opcion == "4": #salir
            print("Saliendo...")
            lista.guardar_en_archivo(NOMBRE_ARCHIVO) # Guardar los datos en el archivo
            break

            
        else:
            print("Opcion Invalida")
                    


MenuIngresar()