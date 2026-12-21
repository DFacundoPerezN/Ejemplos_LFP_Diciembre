
from clases.Nodo import Nodo

archivo = open("Ejemplo 8/entrada.txt",'r',encoding = "utf-8")

#extraemos su información
info = archivo.read()
archivo.close()

#Listas de info
idsAgentes = []
supervisiones = [] #Guarda {"supervisor", "supervisado"}
comunicaciones = [] #Guarda {"emisor", "Receptor"}

separado = info.split("AGENTE")

#guardamos ids de agentes
for i in range(1,len(separado)):
    # encontramos pocision del #
    posFin = separado[i].find('{')
    # el id es el subtring desde AGENTE hasta '{' quitando espacion en blanco
    id = separado[i][:posFin].strip()
    # guardamos el id
    idsAgentes.append(id)

#guardamos relaciones
posInicio = separado[-1].find('}')
infoRelaciones = separado[-1][posInicio+1:].strip()

#print(infoRelaciones)

relaciones = infoRelaciones.split(';')
for i in (0, len(relaciones)-2):
    relacion = relaciones[i]

    if "SUPERVISA" in relacion:
        posInicio = relacion.find("SUPERVISA")
        datos = relacion[posInicio+9:].split("->") # datos = [" supervisor ", " supervisado "]

        supervisiones.append({datos[0].strip(), datos[1].strip()})

    if "COMUNICA" in relacion:
        posInicio = relacion.find("COMUNICA")
        datos = relacion[posInicio+8:].split("->") # datos = [" supervisor ", " supervisado "]

        comunicaciones.append({datos[0].strip(), datos[1].strip()})

for agente in idsAgentes:
    print("Agente: "+ agente)

for s in supervisiones:
    print(s)

for c in comunicaciones:
    print(c)
