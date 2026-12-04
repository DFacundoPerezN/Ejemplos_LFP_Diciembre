# Comentario de una linea

"""
Comentario 
multilinea
"""


# Ingresamos nombre de archivo
nombreArchivo=input("Por favor ingrese el nombre del archivo: ")

#Definimos como abrir el archivo
archivo = open(nombreArchivo,'r',encoding = "utf-8")

#extraemos su información
info = archivo.read()

lineas = info.split('/n')

#Solo la primera linea
lista = lineas[0].split(',')

carnet = lista[0] 
nombre = lista[1] 
apellido = lista[2] 
semestre = lista[3] 

print("DATOS:\n Carnet:", carnet, " \n Nombre: ", nombre, "\n Apellido: ", apellido)