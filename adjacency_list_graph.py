from abstract_graph import AbstractGraph


class AdjacencyListGraph(AbstractGraph):

    def __init__(self, numVertices: int):  # [cite: 49]
        super().__init__(numVertices)
        # Inicializa a lista de adjacência (dicionário de mapeamento destino->peso) 
        self._list = {i: {} for i in range(numVertices)}
        self._edge_count = 0

    def getVertexCount(self) -> int:  # [cite: 51]
        return self._num_vertices

    def getEdgeCount(self) -> int:  # [cite: 52]
        return self._edge_count

    def hasEdge(self, u: int, v: int) -> bool:  # [cite: 53]
        self._validate_index(u, v)
        return v in self._list[u]

    def addEdge(self, u: int, v: int) -> None:  # [cite: 54]
        self._validate_index(u, v)
        if u == v:
            raise ValueError(
                "Grafos devem ser simples. Laços não são permitidos."
            )  # [cite: 70]

        if v not in self._list[u]:  # Garante idempotência [cite: 71]
            self._list[u][v] = 0.0  # Inicializa peso padrão
            self._edge_count += 1

    def removeEdge(self, u: int, v: int) -> None:  # [cite: 55]
        self._validate_index(u, v)
        if v in self._list[u]:
            del self._list[u][v]
            self._edge_count -= 1

    def isSucessor(self, u: int, v: int) -> bool:
        return self.hasEdge(u, v)

    def isPredessor(self, u: int, v: int) -> bool:
        return self.hasEdge(v, u)

    def isDivergent(self, u1: int, v1: int, u2: int, v2: int) -> bool:
        if (u1 == u2) and (v1 != v2):
            return self.hasEdge(u1, v1) and self.hasEdge(u2, v2)
        return False

    def isConvergent(self, u1: int, v1: int, u2: int, v2: int) -> bool:
        if (v1 == v2) and (u1 != u2):
            return self.hasEdge(u1, v1) and self.hasEdge(u2, v2)
        return False

    def isIncident(self, u: int, v: int, x: int) -> bool:
        if self.hasEdge(u, v):
            return x == u or x == v
        return False

    def getVertexInDegree(self, u: int) -> int:
        """Grau de entrada: varre todas as sublistas procurando pelo destino u."""
        self._validate_index(u)
        count = 0
        for src in range(self._num_vertices):
            if u in self._list[src]:
                count += 1
        return count

    def getVertexOutDegree(self, u: int) -> int:
        """Grau de saída: tamanho do dicionário de vizinhos de u."""
        self._validate_index(u)
        return len(self._list[u])  # <--- CERTIFIQUE-SE DE TER O RETURN AQUI

    def setEdgeWeight(self, u: int, v: int, w: float) -> None:
        if self.hasEdge(u, v):
            self._list[u][v] = w
        else:
            raise ValueError(f"A aresta {u} -> {v} não existe.")

    def getEdgeWeight(self, u: int, v: int) -> float:
        self._validate_index(u, v)
        return self._list[u].get(v, 0.0)

    def isEmptyGraph(self) -> bool:
        return self._edge_count == 0

    def isCompleteGraph(self) -> bool:
        n = self._num_vertices
        if n <= 1:
            return True
        return self._edge_count == (n * (n - 1))

    def isConnected(self) -> bool:
        if self._num_vertices <= 1:
            return True
        
        visited = [False] * self._num_vertices
        
        # Constrói listas de adjacência não-direcionadas para fazer a busca de conectividade fraca
        undirected_adj = {i: set() for i in range(self._num_vertices)}
        for u in range(self._num_vertices):
            for v in self._list[u]:
                undirected_adj[u].add(v)
                undirected_adj[v].add(u)
        
        stack = [0]
        visited[0] = True
        while stack:
            curr = stack.pop()
            for neighbor in undirected_adj[curr]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)
                    
        return all(visited)

    def exportToGEPHI(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            f.write("Source,Target,Weight\n")
            for u in range(self._num_vertices):
                for v, weight in self._list[u].items():
                    f.write(f"{u},{v},{weight}\n")