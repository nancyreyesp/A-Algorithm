import numpy as np

class Nodo:
    def __init__(self, tipo, x, y):
        self.tipo = tipo
        self.pos = np.array([x, y])  
        self.vecinos = []
        
    def addvecino(self, nodo: 'Nodo'):
        if nodo not in self.vecinos:
            self.vecinos.append[nodo]
        if self not in nodo.vecinos:
            nodo.vecinos.append[self]

class Grafo:
    def __init__(self):
        self.nodos = [] 
        
    def addNodo(self, tipo, x, y):
        nuevo_nodo = Nodo(tipo, x, y)
        self.nodos.append(nuevo_nodo)
        
    def connect(self, nodo1: 'Nodo', nodo2: 'Nodo'):
        nodo1.addvecino(nodo2)
        
    def printNodos(self):
        for i in enumerate(self.nodos):
            print(f"Nodo {i}: {self.nodos[i]}")


            