'''

Detectar ciclos en un grafo dirigido usando DFS.

Un DFS o Distributed File System es un sistema de almacenamiento 
que permite a múltiples computadoras en una red acceder y compartir 
archivos que están almacenados en diferentes dispositivos físicos.

El objetivo es recorrer un grafo dirigido y determinar 
si existe un ciclo, y además retornar el ciclo encontrado.

Un ciclo ocurre cuando, durante la exploración DFS, vuelves 
a un nodo que ya estaba en la pila de recursion (no solo visitado).


Para completar este objetivo, utilizaremos tres estructuras:

visited = Nodos ya procesados completamente.
stack = Nodos actualmente en el camino del DFS.
path = Guarda el orden del DFS para reconstruir el ciclo.

Así podremos recorrer este grafo sin problemas.

'''

# Código para recorrer el grafo

# Utilizaremos la libreria collections

from collections import defaultdict

class Graph:

    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def find_cycle(self):
        visited = set()
        stack = set()
        path = []

        def dfs(node):
            visited.add(node)
            stack.add(node)
            path.append(node)

            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    if dfs(neighbor):
                        return True
                elif neighbor in stack:
                    idx = path.index(neighbor)
                    print("Ciclo encontrado:", path[idx:])
                    return True

            stack.remove(node)
            path.pop()
            return False

        for node in self.graph:
            if node not in visited and dfs(node):
                return True
        
        print("No hay ciclos por mostrar")
        return False

# Ejemplo para utilizar

g = Graph()
g.add_edge("A", "B")
g.add_edge("B", "C")
g.add_edge("C", "D")
g.add_edge("D", "E")
g.add_edge("E", "F")
g.add_edge("F", "C")

g.find_cycle()