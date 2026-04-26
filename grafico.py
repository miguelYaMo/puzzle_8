import plotly.express as px


def construir_treemap(nodo,nombres,padres,nombre_del_padre): 
    nombre_actual = (str(nodo.Tablero.estado[0]) + "<br>" + str(nodo.Tablero.estado[1]) + "<br>" + 
                     str(nodo.Tablero.estado[2]))  
    
    nombres.append(nombre_actual)
    padres.append(nombre_del_padre)

    for hijo in nodo.hijos: 
        construir_treemap(hijo,nombres,padres,nombre_actual)


def graficar_treemap(raiz):
    padres = []
    nombres = []

    construir_treemap(raiz, nombres, padres, "")

    fig = px.treemap(
        names=nombres,
        parents=padres,
        title="Arbol generado por DFS"
    )

    fig.show()