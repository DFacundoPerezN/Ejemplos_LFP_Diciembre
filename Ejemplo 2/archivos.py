

def leerArchivo(nombreArchivo):
    archivo = open(nombreArchivo,'r',encoding = "utf-8")

    #extraemos su información
    info = archivo.read()
    print(info)
    archivo.close()
    return info

def crearArchivo(contenido):
    with open("Ejemplo 2/salida.txt", "w", encoding="utf-8") as archivo:
        archivo.write(contenido)
    archivo.close()