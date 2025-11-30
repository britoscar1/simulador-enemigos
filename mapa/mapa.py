from collections import deque

class Mapa:
    def __init__(self):
        self.grafo = {}

    def agregar_nodo(self,id_nodo):
        if id_nodo not in self.grafo:
            self.grafo[id_nodo] = []

    def agregar_arista(self, a, b):
        self.agregar_nodo(a)
        self.agregar_nodo(b)

        if b not in self.grafo[a]:
            self.grafo[a].append(b)
        if a not in self.grafo[b]:
            self.grafo[b].append(a)

    def vecinos(self, nodo):
        return self.grafo.get(nodo,[])

    def existe_nodo(self, nodo):
        return nodo in self.grafo
    
    def describir(self):
        print("---MAPA---")
        print(f"Numero de nodos: {len(self.grafo)}")
        for nodo, vecinos in self.grafo.items():
            print(f"Nodo {nodo} -> vecinos: {vecinos}")

    def ruta_mas_corta(self, origen, destino, obstaculos=None):
        if origen not in self.grafo or destino not in self.grafo:
            return None
        
        if obstaculos is None:
            obstaculos = set()

        cola = deque([origen])
        visitados = set([origen])
        padre = {origen: None}

        while cola:
            actual = cola.popleft()
            
            if actual == destino:
                break
            
            for vecino in self.grafo[actual]:
                if vecino not in visitados and (vecino not in obstaculos or vecino == destino):
                    visitados.add(vecino)
                    padre[vecino] = actual
                    cola.append(vecino)

        if destino not in padre:
            return None 
            
        ruta = []
        nodo = destino
        while nodo is not None:
            ruta.append(nodo)
            nodo = padre[nodo]

        ruta.reverse()
        return ruta

    @classmethod
    def mapa_demo(cls):
        # MAPA 5x8
        mapa = cls()
        filas = 5
        columnas = 8

        def nodo(f,c):
            return f * columnas + c

        for f in range(filas):
            for c in range(columnas):
                id_actual = nodo(f,c)
        
                if c < columnas - 1:
                    mapa.agregar_arista(id_actual,nodo(f,c+1))

                if f < filas - 1:
                    mapa.agregar_arista(id_actual, nodo(f+1, c))
        
        return mapa