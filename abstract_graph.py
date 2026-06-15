from abc import ABC, abstractmethod


class AbstractGraph(ABC):

    def __init__(self, num_vertices: int):
        """Inicializa os atributos compartilhados por qualquer tipo de grafo."""
        if num_vertices < 0:
            raise ValueError("O número de vértices não pode ser negativo.")

        self._num_vertices = num_vertices
        # Rótulos (ex: nomes de usuário) e pesos dos vértices 
        self._vertex_labels = [f"User_{i}" for i in range(num_vertices)]
        self._vertex_weights = [0.0] * num_vertices

    def _validate_index(self, *vertices: int) -> None:
        """Método auxiliar para garantir que os índices fornecidos são válidos."""
        for v in vertices:
            if v < 0 or v >= self._num_vertices:
                raise IndexError(
                    f"Índice de vértice inválido: {v}. O grafo possui {self._num_vertices} vértices."
                )

    def set_vertex_label(self, v: int, label: str) -> None:
        self._validate_index(v)
        self._vertex_labels[v] = label

    def get_vertex_label(self, v: int) -> str:
        self._validate_index(v)
        return self._vertex_labels[v]

    # --- API Obrigatória (Métodos Abstratos) ---

    @abstractmethod
    def getVertexCount(self) -> int:  # [cite: 51]
        pass

    @abstractmethod
    def getEdgeCount(self) -> int:  # [cite: 52]
        pass

    @abstractmethod
    def hasEdge(self, u: int, v: int) -> bool:  # [cite: 53]
        pass

    @abstractmethod
    def addEdge(self, u: int, v: int) -> None:  # [cite: 54]
        pass

    @abstractmethod
    def removeEdge(self, u: int, v: int) -> None:  # [cite: 55]
        pass

    @abstractmethod
    def isSucessor(self, u: int, v: int) -> bool:  # [cite: 56]
        pass

    @abstractmethod
    def isPredessor(self, u: int, v: int) -> bool:  # [cite: 56]
        pass

    @abstractmethod
    def isDivergent(self, u1: int, v1: int, u2: int, v2: int) -> bool:  # [cite: 57]
        pass

    @abstractmethod
    def isConvergent(self, u1: int, v1: int, u2: int, v2: int) -> bool:  # [cite: 57]
        pass

    @abstractmethod
    def isIncident(self, u: int, v: int, x: int) -> bool:  # [cite: 58]
        pass

    @abstractmethod
    def getVertexInDegree(self, u: int) -> int:  # [cite: 59]
        pass

    @abstractmethod
    def getVertexOutDegree(self, u: int) -> int:  # [cite: 60]
        pass

    def setVertexWeight(self, v: int, w: float) -> None:  # [cite: 61]
        self._validate_index(v)
        self._vertex_weights[v] = w

    def getVertexWeight(self, v: int) -> float:  # [cite: 62]
        self._validate_index(v)
        return self._vertex_weights[v]

    @abstractmethod
    def setEdgeWeight(self, u: int, v: int, w: float) -> None:  # [cite: 63]
        pass

    @abstractmethod
    def getEdgeWeight(self, u: int, v: int) -> float:  # [cite: 64]
        pass

    @abstractmethod
    def isConnected(self) -> bool:  # [cite: 65]
        pass

    @abstractmethod
    def isEmptyGraph(self) -> bool:  # [cite: 66]
        pass

    @abstractmethod
    def isCompleteGraph(self) -> bool:  # [cite: 67]
        pass

    @abstractmethod
    def exportToGEPHI(self, path: str) -> None:  # [cite: 68]
        pass