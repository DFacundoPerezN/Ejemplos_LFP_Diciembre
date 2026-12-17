class Nodo:

    def __init__(self, label="", padre=None):
        self.label = label
        self.nodoPadre = padre
        self.hijos = []