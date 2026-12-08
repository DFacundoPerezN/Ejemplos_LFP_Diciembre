import archivos
from clases.frutas import Fruta
# Ejemplo inventario 

frutas = []
ARCHIVO_ENTRADA = "Ejemplo 3/productos.lfp"


def cargarFrutas(contenidoArchivo:str):
    """ Recibe un string  
        Manzana,90,BodegaGuatemala
        Uva,70,BodegaAltaVerapaz
        Mandarina,180,Izabal
    """
    filas = contenidoArchivo.split('\n')

    for fila in filas:

        datos = fila.split(',',3)

        nombre = datos[0]
        cantidad = int(datos[1])
        ubicacion = datos[2]

        nuevaFruta = Fruta(nombre, cantidad, ubicacion)

        frutas.append(nuevaFruta)


def frutaMayorCantidad():
    frutaSalida:Fruta
    frutilla:Fruta

    frutaSalida = frutas[0]
    for frutilla in frutas:
        boolMayorCantidad = frutilla.cantidad >= frutaSalida.cantidad

        print(frutilla.cantidad, ">", frutaSalida.cantidad, ": ", boolMayorCantidad )

        if  boolMayorCantidad:
            print(frutilla.nombre, " tiene mayor cantidad que la otra")
            frutaSalida = frutilla

    return frutaSalida
            


while True:
    print("Bienvenido al menú, selecciona una opción: ")
    print("1. Cargar info")
    print("2. Cerrar")
    print("3. Mostrar Frutas")
    print("4. Mostrar Fruta con mayor cantidad")

    entrada = int(input(">> "))
    
    match entrada:
        case 1:
            info = archivos.leerArchivo(ARCHIVO_ENTRADA)
            cargarFrutas(info)

        case 2:
            print("Adios")
            break

        case 3:        
            # Podemos definir el tipo/clase de una varible para mayor orden
            frutilla:Fruta
            print("\n Mostrando frutas... cantidad: ", len(frutas))

            for frutilla in frutas:    
                print("Fruta:", frutilla.nombre+ ", cantidad:",frutilla.cantidad)
            print('\n')

        case 4:
            print('\n')
            print("La fruta con la mayor cantidad es: ")
            print(frutaMayorCantidad().nombre)
            print('\n')

        case _:
            print("Selecciona una opción correcta")

