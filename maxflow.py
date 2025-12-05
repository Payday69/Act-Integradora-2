# Módulo para Flujo Máximo (Ford-Fulkerson)

def bfs_ford_fulkerson(grafo_residual, source, sink, n, padre):
    visitado = [False] * n
    cola = [source]
    visitado[source] = True
    
    while cola:
        u = cola.pop(0)
        
        for v in range(n):
            if not visitado[v] and grafo_residual[u][v] > 0:
                visitado[v] = True
                padre[v] = u
                cola.append(v)
                if v == sink:
                    return True
    
    return False

def ford_fulkerson(n, capacidades, source, sink):
    
    # Crear grafo residual como copia de capacidades
    grafo_residual = [[capacidades[i][j] for j in range(n)] for i in range(n)]
    
    padre = [-1] * n
    flujo_maximo = 0
    
    # Mientras exista un camino aumentante
    while bfs_ford_fulkerson(grafo_residual, source, sink, n, padre):
        # Encontrar la capacidad mínima en el camino encontrado
        flujo_camino = float('inf')
        v = sink
        while v != source:
            u = padre[v]
            flujo_camino = min(flujo_camino, grafo_residual[u][v])
            v = padre[v]
        
        # Actualizar capacidades residuales
        v = sink
        while v != source:
            u = padre[v]
            grafo_residual[u][v] -= flujo_camino
            grafo_residual[v][u] += flujo_camino
            v = padre[v]
        
        flujo_maximo += flujo_camino
        padre = [-1] * n
    
    return flujo_maximo

def imprimir_flujo_maximo(flujo_max):
    print("3. Flujo máximo de información:")
    print(flujo_max)