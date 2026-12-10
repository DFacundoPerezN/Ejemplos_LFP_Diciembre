import archivos
from clases.frutas import Fruta
from logica import cargarFrutas, frutaMayorCantidad, top3Frutas, infoUbicacion
# Ejemplo inventario 

frutas = []

ARCHIVO_ENTRADA = "Ejemplo 3/productos.lfp"

while True:
    print("Bienvenido al menú, selecciona una opción: ")
    print("1. Cargar info")
    print("2. Cerrar")
    print("3. Mostrar Frutas")
    print("4. Mostrar Fruta con mayor cantidad")
    print("5. Mostrar Top 3 frutas con mayor cantidad")
    print("6. Mostrar Datos de ubicacion")

    entrada = int(input(">> "))
    
    match entrada:
        case 1:
            info = archivos.leerArchivo(ARCHIVO_ENTRADA)
            nuevasFrutas = cargarFrutas(info)
            frutas = nuevasFrutas

        case 2:
            print("Adios")
            break

        case 3:        
            # Podemos definir el tipo/clase de una varible para mayor orden
            frutilla:Fruta
            print("\n Mostrando frutas... cantidad: ", len(frutas))

            for frutilla in frutas:    
                print("Fruta:", frutilla.nombre+ ", cantidad:", frutilla.cantidad)
            print('\n')

        case 4:
            print('\n')
            print("La fruta con la mayor cantidad es: ")
            print(frutaMayorCantidad(frutas).nombre)
            print('\n')

        case 5:
            top3 = top3Frutas(frutas)
            print('\n')
            print("Top 3: ", len(top3))
            for frutilla in top3:
                frutilla.imprimirDatos()
            print('\n')

        case 6:
            ubi = input("Ingresa nombre de la ubicacion>> ")
            infoUbicacion(ubi, frutas)

        case _:
            print("Selecciona una opción correcta")

