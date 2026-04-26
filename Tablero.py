from copy import deepcopy


class Tablero(object): 

    def __init__(self,estado):
        self.estado = estado 

    def imprimir_estado(self): 
        for fila in self.estado: 
            print(fila)

    def generar_movimientos(self,visitados): 
       pos_cero = self.encontrar_cero()
       return self.mover_cero(pos_cero,visitados)

    def encontrar_cero(self): 
        for i in range(3): 
            for j in range(3): 
                if self.estado[i][j] == 0: 
                    return (i,j)

    def mover_cero(self,pos_cero,visitados): 
        # Izquierda, derecha, abajo, arriba
        direcciones = [(0,-1),(0,1),(1,0),(-1,0)]
        movimientos_generados = []

        for dir in direcciones: 
            
            f = dir[0] + pos_cero[0]
            c = dir[1] + pos_cero[1]

            if (f>=0 and c >=0) and (f<3 and c<3):
                    configuracion = self.swap(pos_cero,dir)
                    if configuracion not in visitados: 
                        movimientos_generados.append(configuracion)
        
        return movimientos_generados

    def swap(self,pos_cero,direccion): 
        f = pos_cero[0] + direccion[0]
        c = pos_cero[1] + direccion[1]
        
        aux = deepcopy(self.estado)
        aux[pos_cero[0]][pos_cero[1]] = aux[f][c]
        aux[f][c] = 0

        return aux 

if __name__ == '__main__':

    def imprimir_matriz(matriz): 
        for fila in matriz: 
            print(fila)

    solucion = [[1,2,3],[4,5,6],[7,8,9]] 
    estado_inicial = [[1,2,3],[4,0,6],[7,8,5]]
    
    tablero = Tablero(estado_inicial)
    print("Estado incial")
    tablero.imprimir_estado()
    print("____________________")

    visitados = []
    '''
    #En este caso no deberia de imprimirse nada
    visitados = [[[1,2,3],[4,6,0],[7,8,5]],
                 [[1,0,3],[4,2,6],[7,8,5]],
                 [[1,2,3],[0,4,6],[7,8,5]],
                 [[1,2,3],[4,8,6],[7,0,5]]
                 ]
    '''
    estados = tablero.generar_movimientos(visitados)
    
    for estado in estados:
        imprimir_matriz(estado)
        print("____________________")