from  EJERCICIOS.ejercicio1 import ejercicio_1
from  EJERCICIOS.ejercicio2 import ejercicio_2
from  EJERCICIOS.ejercicio3 import ejercicio_3
from  EJERCICIOS.ejercicio4 import ejercicio_4

#   carpeta.carpeta.archivo         funcion

def menuPrincipal():
    while True: 
        print(" \n\n :: Menu Principal :: ")
        print("1.- Ejercicio 1")
        print("2.- Ejercicio 2")
        print("3.- Ejercicio 3")
        print("4.- Ejercicio 4")
        print("5.- Salir")
        
        op=int(input("Elija la opcion deseada:  "))
        print()
        match(op):
            case 1: 
                ejercicio_1()
                print()
            case 2: 
                ejercicio_2()
                print()
            case 3: 
                ejercicio_3()
                print()
            case 4: 
                ejercicio_4()
                print()
            case 5:
                print("Hasta pronto")
                break
            case _:
                print ("Opcion no valida")
                