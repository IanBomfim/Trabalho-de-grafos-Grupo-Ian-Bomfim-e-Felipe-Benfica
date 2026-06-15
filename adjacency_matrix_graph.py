from abstract_graph import AbstractGraph

class AdjacencyMatrixGraph(AbstractGraph):

    def __init__(self, numVertices: int):  # [cite: 48]
        super().__init__(numVertices)
        # Inicializa a matriz de adjacência com False (sem arestas)
        self._matrix = [
            [False] * numVertices for _ in range(numVertices)
        ]  # 
        # Inicializa a matriz de pesos com 0.0
        self._weights = [[0.0] * numVertices for _ in range(numVertices)]
        self._edge_count = 0

    def getVertexCount(self) -> int:  # [cite: 51]
        return self._num_vertices

    def getEdgeCount(self) -> int:  # [cite: 52]
        return self._edge_count

    def hasEdge(self, u: int, v: int) -> bool:  # [cite: 53]
        self._validate_index(u, v)
        return self._matrix[u][v]

    def addEdge(self, u: int, v: int) -> None:  # [cite: 54]
        self._validate_index(u, v)
        if u == v:
            raise ValueError(
                "Grafos devem ser simples. Laços não são permitidos."
            )  # [cite: 70]

        if not self._matrix[u][v]:  # Garante idempotência [cite: 71]
            self._matrix[u][v] = True
            self._edge_count += 1

    def removeEdge(self, u: int, v: int) -> None:  # [cite: 55]
        self._validate_index(u, v)
        if self._matrix[u][v]:
            self._matrix[u][v] = False
            self._weights[u][v] = 0.0
            self._edge_count -= 1

    def isSucessor(self, u: int, v: int) -> bool:
        """Diz se v é sucessor de u (existe aresta u -> v)."""
        return self.hasEdge(u, v)

    def isPredessor(self, u: int, v: int) -> bool:
        """Diz se v é predecessor de u (existe aresta v -> u)."""
        return self.hasEdge(v, u)

    def isDivergent(self, u1: int, v1: int, u2: int, v2: int) -> bool:
        """Arestas distintas partem da mesma origem para destinos diferentes."""
        if (u1 == u2) and (v1 != v2):
            return self.hasEdge(u1, v1) and self.hasEdge(u2, v2)
        return False

    def isConvergent(self, u1: int, v1: int, u2: int, v2: int) -> bool:
        """Arestas distintas chegam ao mesmo destino vindo de origens diferentes."""
        if (v1 == v2) and (u1 != u2):
            return self.hasEdge(u1, v1) and self.hasEdge(u2, v2)
        return False

    def isIncident(self, u: int, v: int, x: int) -> bool:
        """Verifica se o vértice x é uma das extremidades da aresta u -> v."""
        if self.hasEdge(u, v):
            return x == u or x == v
        return False

    def getVertexInDegree(self, u: int) -> int:
        """Grau de entrada: conta quantas arestas chegam na coluna 'u'."""
        self._validate_index(u)
        return sum(1 for src in range(self._num_vertices) if self.hasEdge(src, u))

    def getVertexOutDegree(self, u: int) -> int:
        """Grau de saída: conta quantas arestas saem da linha 'u'."""
        self._validate_index(u)
        return sum(1 for dest in range(self._num_vertices) if self.hasEdge(u, dest))

    def setEdgeWeight(self, u: int, v: int, w: float) -> None:
        """Define o peso da aresta se ela existir."""
        if self.hasEdge(u, v):
            self._weights[u][v] = w
        else:
            raise ValueError(f"A aresta {u} -> {v} não existe para aplicar peso.")

    def getEdgeWeight(self, u: int, v: int) -> float:
        """Retorna o peso da aresta."""
        self._validate_index(u, v)
        return self._weights[u][v]

    def isEmptyGraph(self) -> bool:
        """Grafo vazio não possui nenhuma aresta."""
        return self._edge_count == 0

    def isCompleteGraph(self) -> bool:
        """Grafo direcionado simples completo possui N * (N - 1) arestas."""
        n = self._num_vertices
        if n <= 1:
            return True
        return self._edge_count == (n * (n - 1))

    def isConnected(self) -> bool:
        """Verifica conectividade fraca convertendo mentalmente para não-direcionado (DFS)."""
        if self._num_vertices <= 1:
            return True
        
        visited = [False] * self._num_vertices
        
        def dfs(start):
            stack = [start]
            visited[start] = True
            while stack:
                curr = stack.pop()
                for neighbor in range(self._num_vertices):
                    # Na conectividade fraca, checamos ida (curr->neighbor) OU volta (neighbor->curr)
                    if not visited[neighbor] and (self._matrix[curr][neighbor] or self._matrix[neighbor][curr]):
                        visited[neighbor] = True
                        stack.append(neighbor)
                        
        dfs(0)
        return all(visited)

    def exportToGEPHI(self, path: str) -> None:
        """Gera um arquivo CSV simples de arestas legível pelo Gephi."""
        with open(path, "w", encoding="utf-8") as f:
            f.write("Source,Target,Weight\n")
            for u in range(self._num_vertices):
                for v in range(self._num_vertices):
                    if self._matrix[u][v]:
                        f.write(f"{u},{v},{self._weights[u][v]}\n")