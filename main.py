# main.py

import sys
import os
from mst import prim_mst, imprimir_mst
from tsp import tsp_fuerza_bruta, imprimir_tsp
from maxflow import ford_fulkerson, imprimir_flujo_maximo

def leer_datos_desde_archivo(nombre_archivo):
    
    ruta_completa = r"C:\Users\ernes\Downloads\Python\Integradora 2\\" + nombre_archivo
    
    print(f"Intentando abrir: {ruta_completa}")
    
    with open(ruta_completa, 'r') as archivo:
        lineas = archivo.readlines()
    
    indice = 0
    
    # Leer número de colonias
    n = int(lineas[indice].strip())
    indice += 1
    
    # Leer source y sink
    source_sink = list(map(int, lineas[indice].strip().split()))
    source = source_sink[0]
    sink = source_sink[1]
    indice += 1
    
    # Leer matriz de distancias
    distancias = []
    for i in range(n):
        fila = list(map(int, lineas[indice].strip().split()))
        distancias.append(fila)
        indice += 1
    
    # Leer matriz de capacidades
    capacidades = []
    for i in range(n):
        fila = list(map(int, lineas[indice].strip().split()))
        capacidades.append(fila)
        indice += 1
    
    return n, source, sink, distancias, capacidades

def main():
    
    # Pedir al usuario el nombre del archivo
    print("Archivos disponibles: test1.txt, test2.txt, test3.txt")
    nombre_archivo = input("Ingresa el nombre del archivo de prueba: ")
    
    try:
        # Leer datos de entrada desde el archivo
        n, source, sink, distancias, capacidades = leer_datos_desde_archivo(nombre_archivo)
        
        print("\n" + "="*50)
        print("RESULTADOS:")
        print("="*50 + "\n")
        
        # 1. Árbol de Expansión Mínima (Cableado óptimo con fibra óptica)
        aristas_mst = prim_mst(n, distancias)
        imprimir_mst(aristas_mst)
        
        # 2. Problema del Viajero (TSP - Ruta de correspondencia)
        ruta, distancia = tsp_fuerza_bruta(n, distancias)
        imprimir_tsp(ruta, distancia)
        
        # 3. Flujo Máximo (Capacidad máxima de transmisión)
        flujo_max = ford_fulkerson(n, capacidades, source, sink)
        imprimir_flujo_maximo(flujo_max)
        
    except FileNotFoundError:
        print(f"ERROR: No se encontró el archivo '{nombre_archivo}'")
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    main()