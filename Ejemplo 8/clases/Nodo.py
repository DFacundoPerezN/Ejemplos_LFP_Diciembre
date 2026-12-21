class Nodo:

    def __init__(self, label="", padre=None):
        self.label = label
        self.nodoCoordinador = None
        self.nodoReceptor = None