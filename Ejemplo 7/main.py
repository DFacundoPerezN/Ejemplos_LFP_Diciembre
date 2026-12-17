import graphviz
import clases.Grafico 
from clases.Nodo import Nodo


nodo0 = Nodo("Suma \\n 9.82")

nodo1 = Nodo("4.5","N0")
nodo2 = Nodo("5.32", "N0")

nodo0.hijos = [nodo1, nodo2]

listaNodos = [nodo0]

dot = graphviz.Digraph(
    name="Operaciones",
    format= "jpg",
    graph_attr={"rankdir": "TB", "label": "Resultado de operaciones", "labelloc": "t"},
)

with dot.subgraph(name="Lista") as comp:
    comp.attr("node", shape="oval",fontcolor="red",)

    for num in range(len(listaNodos)):
        nodo = listaNodos[num]
        comp.node("N"+str(num), nodo.label)

        for numHijo in range(len(nodo.hijos)):
            comp.edge("N"+str(num),"N"+str(num)+str(numHijo)) # "N0", "N00"

dot.render("Ejemplo 7/Graficas/Operaciones.dot", outfile="Ejemplo 7/Graficas/operaciones.jpg")
