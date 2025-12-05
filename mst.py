# Módulo para Árbol de Expansión Mínima

def prim_mst(n, distancias):
    
    visitado = [False] * n
    aristas_mst = []
    
    # Comenzar desde el nodo 0
    visitado[0] = True
    
    for _ in range(n - 1):
        min_peso = float('inf')
        u, v = -1, -1
        
        # Encontrar la arista de peso mínimo que conecta 
        # un nodo visitado con uno no visitado
        for i in range(n):
            if visitado[i]:
                for j in range(n):
                    if not visitado[j] and distancias[i][j] > 0:
                        if distancias[i][j] < min_peso:
                            min_peso = distancias[i][j]
                            u, v = i, j
        
        if u != -1 and v != -1:
            aristas_mst.append((u, v, min_peso))
            visitado[v] = True
    
    return aristas_mst

def numero_a_letra(num):
    return chr(ord('A') + num)

def imprimir_mst(aristas_mst):
    print("1. Forma de cablear las colonias con fibra:")
    for u, v, peso in aristas_mst:
        print(f"({numero_a_letra(u)},{numero_a_letra(v)})")
    print()