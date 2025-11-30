from collections import deque

class Mapa:
    def __init__(self):
        # Constructor del mapa
        self.grafo = {}

    def agregar_nodo(self,id_nodo):
        # agrega un nodo al mapa si no existe
        if id_nodo not in self.grafo:
            self.grafo[id_nodo] = []

    def agregar_arista(self, a, b):
        # conectar los nodos de manera bidireccional

        self.agregar_nodo(a)
        self.agregar_nodo(b)

        if b not in self.grafo[a]:
            self.grafo[a].append(b)
        if a not in self.grafo[b]:
            self.grafo[b].append(a)

    def vecinos(self, nodo):
        # regresa la lista de vecinos de un nodo

        return self.grafo.get(nodo,[])

    def existe_nodo(self, nodo):
        # verifica si existe un nodo en el mapa
        return nodo in self.grafo
    
    def describir(self):
        # Imprime descripcion del mapa(numero de nodos y conexiones)

        print("---MAPA---")
        print(f"Numero de nodos: {len(self.grafo)}")
        for nodo, vecinos in self.grafo.items():
            print(f"Nodo {nodo} -> vecinos: {vecinos}")

    def ruta_mas_corta(self, origen, destino):
        if origen not in self.grafo or destino not in self.grafo:
            return None

        cola = deque([origen])
        visitados = set([origen])
        padre = {origen:None}

        while cola:
            actual = cola.popleft()
            
            if actual == destino:
                break
            
            for vecino in self.grafo[actual]:
                if vecino not in visitados:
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
    # crea un mapa de 20 nodos en cuadricula 5x4
    # numerado de izq a der y arriba abajo

        mapa = cls()
        filas = 4
        columnas = 5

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