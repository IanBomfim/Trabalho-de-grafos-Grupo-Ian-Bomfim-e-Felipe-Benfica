import json
import os
from adjacency_list_graph import AdjacencyListGraph
from adjacency_matrix_graph import AdjacencyMatrixGraph

# Definição das fontes de dados conforme as especificações do trabalho prático
ARQUIVOS_GRAFOS = [
    {"nome": "Grafo 1: Comentários", "arquivo": "grafo1_comentarios.json"},
    {"nome": "Grafo 2: Fechamentos", "arquivo": "grafo2_fechamentos.json"},
    {"nome": "Grafo 3: Revisões e Aprovações", "arquivo": "grafo3_revisoes.json"},
    {"nome": "Grafo 4: Integrado Ponderado", "arquivo": "grafo_integrado.json"}
]


def executar_testes_grafo(nome_cenario, caminho_json):
    print("\n" + "=" * 60)
    print(f"Processando cenário: {nome_cenario}")
    print("=" * 60)

    if not os.path.exists(caminho_json):
        print(f"Erro: O arquivo '{caminho_json}' não foi encontrado no diretório atual.")
        return

    # 1. Carga do arquivo JSON estruturado pelo extrator
    with open(caminho_json, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    num_vertices = len(dados["nodes"])
    print(f"Leitura concluída. Total de vértices identificados: {num_vertices}")

    # 2. Instanciação das classes concretas conforme os construtores exigidos
    grafo_matriz = AdjacencyMatrixGraph(num_vertices)
    grafo_lista = AdjacencyListGraph(num_vertices)

    # 3. Definição dos rótulos dos vértices
    for node in dados["nodes"]:
        uid = node["id"]
        username = node["label"]
        grafo_matriz.set_vertex_label(uid, username)
        grafo_lista.set_vertex_label(uid, username)

    # 4. Inserção das arestas e pesos nas respectivas estruturas de dados
    for edge in dados["edges"]:
        origem = edge["source"]
        destino = edge["target"]
        peso = edge["weight"]

        # Alimentação da estrutura em Matriz de Adjacência
        grafo_matriz.addEdge(origem, destino)
        grafo_matriz.setEdgeWeight(origem, destino, peso)

        # Alimentação da estrutura em Lista de Adjacência
        grafo_lista.addEdge(origem, destino)
        grafo_lista.setEdgeWeight(origem, destino, peso)

    # 5. Demonstração dos métodos obrigatórios de consulta da API
    print("\n[Validação dos Métodos Globais da API]")
    print(f"  getVertexCount(): Matriz = {grafo_matriz.getVertexCount()} | Lista = {grafo_lista.getVertexCount()}")
    print(f"  getEdgeCount():   Matriz = {grafo_matriz.getEdgeCount()} | Lista = {grafo_lista.getEdgeCount()}")
    print(f"  isEmptyGraph():   Matriz = {grafo_matriz.isEmptyGraph()} | Lista = {grafo_lista.isEmptyGraph()}")
    print(f"  isCompleteGraph(): Matriz = {grafo_matriz.isCompleteGraph()} | Lista = {grafo_lista.isCompleteGraph()}")
    print(f"  isConnected() (Conectividade Fraca): Matriz = {grafo_matriz.isConnected()} | Lista = {grafo_lista.isConnected()}")

    # Execução de testes de adjacência focados no vértice de índice 0
    if num_vertices > 0:
        rotulo_v0 = grafo_matriz.get_vertex_label(0)
        print(f"\n[Análise de Métodos para o Vértice 0 - Usuário: '{rotulo_v0}']")
        print(f"  getVertexInDegree():  {grafo_matriz.getVertexInDegree(0)}")
        print(f"  getVertexOutDegree(): {grafo_matriz.getVertexOutDegree(0)}")
        
        if num_vertices > 1:
            rotulo_v1 = grafo_matriz.get_vertex_label(1)
            print(f"  hasEdge(0, 1) para '{rotulo_v1}': {grafo_matriz.hasEdge(0, 1)}")
            print(f"  isSucessor(0, 1): {grafo_matriz.isSucessor(0, 1)}")
            print(f"  isPredessor(0, 1): {grafo_matriz.isPredessor(0, 1)}")

    # 6. Teste de Resiliência e Lançamento de Exceções
    print("\n[Teste de Tratamento de Exceções da API]")
    try:
        print("  Tentando ler grau de saída de um índice de vértice inválido...")
        grafo_matriz.getVertexOutDegree(num_vertices + 100)
    except IndexError as erro:
        print(f"  Sucesso: A exceção de índice foi capturada corretamente: {erro}")

    try:
        if num_vertices > 0:
            print("  Tentando inserir um laço restrito (0 -> 0)...")
            grafo_matriz.addEdge(0, 0)
    except ValueError as erro:
        print(f"  Sucesso: A exceção de operação inválida foi capturada corretamente: {erro}")

    # 7. Exportação dos dados consolidados para o software de visualização Gephi
    prefixo_saida = caminho_json.replace(".json", ".csv")
    nome_arquivo_gephi = f"gephi_{prefixo_saida}"
    grafo_lista.exportToGEPHI(nome_arquivo_gephi)
    print(f"\nArquivo de exportação '{nome_arquivo_gephi}' gerado com sucesso.")


if __name__ == "__main__":
    print("Iniciando a execução integrada dos testes do repositório.")
    
    for cenario in ARQUIVOS_GRAFOS:
        executar_testes_grafo(cenario["nome"], cenario["arquivo"])
        
    print("\n" + "=" * 60)
    print("Execução de testes finalizada para todos os subgrafos estruturados.")
    print("=" * 60)