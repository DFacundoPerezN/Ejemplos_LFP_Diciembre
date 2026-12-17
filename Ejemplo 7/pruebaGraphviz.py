import graphviz

dot = graphviz.Digraph(name="Diagrama Ejemplo",comment="Prueba", format="jpg")

dot.node("N0","Inicio", shape="oval")
dot.node("N1", "Proceso", shape="box")
dot.node("N2", "Final", shape="triangle")

dot.edges([("N0","N1"),("N1","N2")])
dot.edge("N2","N0", label="reiniciar")

dot.render("Ejemplo 7/Flujo", outfile="Ejemplo 7/Flujo.jpg")