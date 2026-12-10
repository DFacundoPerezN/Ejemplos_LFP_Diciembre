#Clase Fruta

class Fruta:
    def __init__(self, nombre:str, cantidad:int, ubicacion:str):
        self.nombre = nombre
        self.cantidad = cantidad
        self.ubicacion = ubicacion

    def imprimirDatos(self):
        print("Fruta:", self.nombre+ ", cantidad:", self.cantidad, ", ubicacion:", self.ubicacion)