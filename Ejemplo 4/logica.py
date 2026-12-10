from clases.frutas import Fruta

def cargarFrutas(contenidoArchivo:str):
    frutas = []

    """ Archivo parecido al proyecto:
        {
        "Frutas":[
            "Fruta": 
                { 
                "nombre": "Manzana";
                "cantidad": 90;
                "ubicacion": "Quiche"
                };                
            "Fruta": 
                { 
                "nombre": "Mandarina";
                "cantidad": 56;
                "ubicacion": "Santa Rosa"
                };
            ]
        }

    """
    filas = contenidoArchivo.split('\n')

    for fila in filas:

        datos = fila.split(',',3)

        nombre = datos[0]
        cantidad = int(datos[1]) # Guardar como int
        ubicacion = datos[2]

        nuevaFruta = Fruta(nombre, cantidad, ubicacion)

        frutas.append(nuevaFruta)

    return frutas

def frutaMayorCantidad(frutas):
    frutaSalida:Fruta
    frutilla:Fruta

    frutaSalida = frutas[0]

    for frutilla in frutas:
        boolMayorCantidad = frutilla.cantidad > frutaSalida.cantidad

        print(frutilla.cantidad, ">", frutaSalida.cantidad, ": ", boolMayorCantidad )

        if  boolMayorCantidad:
            print(frutilla.nombre, " tiene mayor cantidad que la otra")
            frutaSalida = frutilla

    return frutaSalida

def top3Frutas(frutas):
    long = len(frutas)

    for i in range(long):
        cambio = False

        for j in range(0, long-i-1):
            if frutas[j].cantidad > frutas[j+1].cantidad:

                frutilla = frutas[j+1]
                frutas[j+1] = frutas[j]
                frutas[j] = frutilla

                cambio = True

        if not cambio:
            break

    return frutas[:4] 

def infoUbicacion(ubicacion, frutas):
    frutasUbicacion = []
    cantidades = []

    for frutilla in frutas:
        if frutilla.ubicacion == ubicacion:
            frutasUbicacion.append(frutilla.nombre)
            cantidades.append(frutilla.cantidad)

    print("Frutas de la ubicacion: ", frutasUbicacion)

    print("Promedio de cantidades: ", (sum(cantidades)/len(cantidades)))

    