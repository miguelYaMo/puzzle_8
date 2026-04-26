from Tablero import Tablero
from grafico import graficar_treemap

import sys
sys.setrecursionlimit(100000)  # o mas si es necesario

iteracion = 0

class Nodo(object): 

    def __init__(self,Tablero): 
        self.Tablero = Tablero
        self.hijos = []

    def bpp(self,solucion,visitados=[]): 
        
        global iteracion
        iteracion+=1
        print(f'Iteracion: {iteracion} / {self.Tablero.estado}')

        if self.Tablero.estado == solucion: 
            return [self]
        
        if self.Tablero.estado in visitados: 
            return None
        
        visitados.append(self.Tablero.estado)

        self.hijos = []
        lista_conf = self.Tablero.generar_movimientos(visitados)
        for conf in lista_conf: 
            self.hijos.append(Nodo(Tablero(conf)))

        for h in self.hijos: 
            camino = h.bpp(solucion,visitados)
            if camino != None: 
                camino.append(self)
                return camino
        return None
        
if __name__ == '__main__':
    #conf_inicial = [[1,2,3],[4,5,6],[7,8,0]]
    conf_inicial = [[1,2,3],[0,5,6],[4,7,8]] 
    estado_inicial = Tablero(conf_inicial)
    meta = [[1,2,3],[4,5,6],[7,8,0]]

    nodo = Nodo(estado_inicial)

    visitados = []
    solucion = nodo.bpp(meta,visitados)
    
    for paso in reversed(solucion):
        for columna in paso.Tablero.estado: 
            print(columna)
        print("------------")

    graficar_treemap(nodo)