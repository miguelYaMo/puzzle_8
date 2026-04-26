class Nodo(): 

    def __init__(self,conf_tablero,padre): 
        self.conf_tablero = conf_tablero
        self.padre = padre
        self.hijos = []
    
    def solucion_DFS(self, solucion): 
        pass
    
    def comprobar_respuesta(self,solucion):
        if self.conf_tablero == solucion:
            return True
        
        return False 
    
    def comprobar_mov_no_usado(self,visitados):     
        # Ya fue visitado
        if self.conf_tablero in visitados: 
            return True
        
        # Aun no es visitado
        return False

    #Funciones del tablero

    def imprimir_tablero(self): 
        for i in range(3): 
            print(self.conf_tablero[i])
    
    def generar_conf(self): 
        conf_validas = []
        pos = self.hallar_cero()

        for dir in range(4): 
            if self.validar_pos_mov(pos,dir) == True: 
                conf_validas.append(self.swap(dir,pos))

        return conf_validas
    
    def hallar_cero(self): 
        
        for i in range(3): 
            for j in range(3): 
                if self.conf_tablero[i][j] == 0:                
                    return [i,j] 
                
    def validar_pos_mov(self,pos,dir): 
        # dir: Arriba, abajo, izquierda, derecha
        movimientos = [(-1,0),(1,0),(0,-1),(0,1)]
        nueva_pos = (pos[0] + movimientos[dir][0], pos[1] + movimientos[dir][1]) 

        if nueva_pos[0]<3 and nueva_pos[1]<3  and nueva_pos[0]>=0 and nueva_pos[1] >= 0: 
            return True 
        
        return False
    
    def swap(self,dir,pos_cero):
        # Movimiento a efectuar
        movimientos = [(-1,0),(1,0),(0,-1),(0,1)]
        nueva_pos = (pos_cero[0] + movimientos[dir][0], pos_cero[1] + movimientos[dir][1]) 

        # Copiar matriz vieja en nueva  
        matriz_nueva = []
        matriz_nueva = []
        for fila in self.conf_tablero:
            matriz_nueva.append(fila[:])

        # Modificar y retornar matriz nueva
        aux = matriz_nueva[nueva_pos[0]][nueva_pos[1]]
        matriz_nueva[nueva_pos[0]][nueva_pos[1]] = 0
        matriz_nueva[pos_cero[0]][pos_cero[1]] = aux 

        return matriz_nueva

solucion = [[1,2,3],[8,0,4],[7,6,5]]
inicio = [[1,2,3],[8,0,4],[7,5,6]] #[[3,8,1],[0,2,7],[4,6,5]]

raiz = Nodo(inicio,None)
print("...INICIO....")
#raiz.solucion_DFS(solucion)

'''
aux = raiz.generar_conf()
for matriz in aux:
    for i in range(3): 
        for j in range(3): 
            print(f'{matriz[i][j]} ',end="")
        print("")
    print("-------------")
'''