class Tablero(object): 

    def __init__(self,estado,solucion=[[1,2,3],[8,0,4],[7,6,5]]):
        self.conf_tablero = estado  
        self.solucion = solucion

    def imprimir_tablero(self): 
        for i in range(3): 
            print(self.conf_tablero[i])
        # Implementacion clase (terminarlo despues)
        #print(str(self.estado[0])+"\n"+)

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
        for fila in self.conf_tablero:      #Se puede hacer por deepcopy
            matriz_nueva.append(fila[:])

        # Modificar y retornar matriz nueva
        aux = matriz_nueva[nueva_pos[0]][nueva_pos[1]]
        matriz_nueva[nueva_pos[0]][nueva_pos[1]] = 0
        matriz_nueva[pos_cero[0]][pos_cero[1]] = aux 

        return matriz_nueva

    def comprobar_solucion(self): 
        return self.conf_tablero == self.solucion

if __name__ == '__main__': 
    
    estado_inicial = ([8,3,2],[4,5,6],[7,1,0])
    tablero = Tablero(estado_inicial)
    tablero.imprimir_tablero()