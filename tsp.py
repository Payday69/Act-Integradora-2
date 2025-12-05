# Módulo para el Problema del Viajero (TSP)

from itertools import permutations

def tsp_fuerza_bruta(n, distancias):
    
    # Nodos a visitar (excluyendo el inicial que es 0)
    nodos = list(range(1, n))
    
    mejor_ruta = None
    mejor_distancia = float('inf')
    
    # Probar todas las permutaciones
    for perm in permutations(nodos):
        ruta = [0] + list(perm) + [0]
        distancia_total = 0
        
        # Calcular distancia total de esta ruta
        valida = True
        for i in range(len(ruta) - 1):
            if distancias[ruta[i]][ruta[i+1]] == 0:
                valida = False
                break
            distancia_total += distancias[ruta[i]][ruta[i+1]]
        
        if valida and distancia_total < mejor_distancia:
            mejor_distancia = distancia_total
            mejor_ruta = ruta
    
    return mejor_ruta, mejor_distancia

def numero_a_letra(num):
    return chr(ord('A') + num)

def imprimir_tsp(ruta, distancia):
    print("2. Ruta para repartir correspondencia:")
    if ruta:
        ruta_letras = [numero_a_letra(nodo) for nodo in ruta]
        print(" -> ".join(ruta_letras))
    else:
        print("No se encontró una ruta válida")
    print()