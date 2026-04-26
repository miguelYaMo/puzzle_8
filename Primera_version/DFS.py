from Primera_version.tablero import Tablero 
from Primera_version.Nodo import Nodo 

def agregar_estados(visitado,estados_generados): 
    #pila.extend([i for i in estados_generados if i not in pila])
    return [i for i in estados_generados if i not in visitado]


def DFS(Raiz): 

    visitado = list()
    pila = list()
    estados_generados = list()

    pila = [Raiz]

    intento = 0

    while pila: 
        nodo = pila.pop()

        #if nodo.estado.conf_tablero not in visitado: 

        if nodo.estado.comprobar_solucion(): 
            return nodo

        visitado.append(nodo.estado.conf_tablero)
        estados_generados = agregar_estados(visitado,nodo.estado.generar_conf())    

        for estado_generado in estados_generados: 
            hijo = Nodo(Tablero(estado_generado),nodo)
            pila.append(hijo)

        print(f'-------{intento}--------')
        nodo.estado.imprimir_tablero()
        intento += 1

    return None


def imprimir_rama_solucion(Nodo): 
    camino = list()

    while Nodo.padre is not None: 
        camino.append(Nodo.estado)
        Nodo = Nodo.padre

    camino.reverse()

    for paso in camino: 
       paso.imprimir_tablero()
       print("-"*20)        

    print(f'len_camino: {len(camino)}')

if __name__ == '__main__': 

    # conf_inicial = ([1,2,4],[0,5,6],[8,3,7]) No pudo
    # conf_inicial = [[7,2,0],[8,3,4],[1,6,5]] Si pudo
    conf_inicial = [[1,2,3],[8,6,4],[7,0,5]]   #Si pudo
    tablero_inicial = Tablero(conf_inicial)

    Raiz = Nodo(tablero_inicial,None)

    solucion = DFS(Raiz)
    print(solucion)

    print("."*20)
    imprimir_rama_solucion(solucion)

#Instalar godot