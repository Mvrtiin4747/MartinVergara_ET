
from funciones import *
from os import system


while True:
    try:
        system ("pause")

        print (" Menu Principal")
        print ("1. Stock por plataforma")
        print ("2. Busqueda de juegos por rango de precio")
        print ("3. Actualizar precio de juego")
        print ("4. Agregar juego")
        print ("5. Eliminar juego")
        print ("6. Salir")

        opcion = int(input("Seleccione : "))

        match opcion:
            case 1:pass
            case 2:pass
            case 3:pass
            case 4:pass
            case 5:pass
            case 6:break
            case _:
                print ("Opcion invalida")

    except Exception as e:
        print (f"Error {e}")