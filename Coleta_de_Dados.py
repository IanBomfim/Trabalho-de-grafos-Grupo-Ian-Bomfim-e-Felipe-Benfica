import json
import time
import requests

REPOSITORY_OWNER = "espressif"
REPOSITORY_NAME = "arduino-esp32"
GITHUB_TOKEN = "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"

url = "https://api.github.com/graphql"
headers = {"Authorization": f"Bearer {GITHUB_TOKEN}"}

query = """
query($owner: String!, $name: String!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    pullRequests(first: 50, after: $cursor) {
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        number
        author { login }
        mergedBy { login }
        latestReviews(first: 20) {
          nodes {
            author { login }
            state
          }
        }
        comments(first: 30) {
          nodes {
            author { login }
          }
        }
      }
    }
  }
}
"""

user_to_id_map = {}
current_id = 0

# Estruturas separadas para cada tipo de grafo exigido pelo professor
grafo1_edges = {}  # Comentários (Peso 2)
grafo2_edges = {}  # Fechamento/Assignee (Peso 3 ou 5)
grafo3_edges = {}  # Revisões/Aprovações (Peso 4)
grafo_integrado_edges = {}  # Combinação Ponderada de Tudo


def get_or_create_user_id(username):
    global current_id
    if not username:
        return None
    if username not in user_to_id_map:
        user_to_id_map[username] = current_id
        current_id += 1
    return user_to_id_map[username]


def add_edge(graph_dict, source, target, weight=1.0):
    """Adiciona ou acumula peso em um dicionário de arestas específico."""
    if source and target and source != target:
        src_id = get_or_create_user_id(source)
        tgt_id = get_or_create_user_id(target)
        if src_id is not None and tgt_id is not None:
            pair = (src_id, tgt_id)
            graph_dict[pair] = graph_dict.get(pair, 0.0) + weight


print("Iniciando a extração oficial de acordo com as diretrizes do TP...")

has_next_page = True
cursor = None
page_count = 0
MAX_PAGES = 30  # Altere para o volume desejado pelo grupo

while has_next_page and page_count < MAX_PAGES:
    page_count += 1
    print(f"Baixando lote {page_count}...")

    variables = {
        "owner": REPOSITORY_OWNER,
        "name": REPOSITORY_NAME,
        "cursor": cursor,
    }

    try:
        response = requests.post(
            url, json={"query": query, "variables": variables}, headers=headers
        )
        if response.status_code != 200:
            break

        res_data = response.json()
        prs = (
            res_data.get("data", {})
            .get("repository", {})
            .get("pullRequests", {})
            .get("nodes", [])
        )

        for pr in prs:
            author_obj = pr.get("author")
            if not author_obj:
                continue
            pr_author = author_obj.get("login")
            get_or_create_user_id(pr_author)

            # --- GRAFO 1: Comentários em PRs (Peso 2) ---
            comments = pr.get("comments", {}).get("nodes", [])
            for comment in comments:
                comm_author_obj = comment.get("author")
                if comm_author_obj:
                    commenter = comm_author_obj.get("login")
                    # Grafo 1 isolado (peso padrão ou acumulado por ocorrência)
                    add_edge(grafo1_edges, commenter, pr_author, 1.0)
                    # Grafo Integrado aplicando Peso 2
                    add_edge(grafo_integrado_edges, commenter, pr_author, 2.0)

            # --- GRAFO 2: Merges / Fechamentos de PR por outro usuário (Peso 5) ---
            merged_by_obj = pr.get("mergedBy")
            if merged_by_obj:
                merger = merged_by_obj.get("login")
                # Grafo 2 isolado
                add_edge(grafo2_edges, merger, pr_author, 1.0)
                # Grafo Integrado aplicando Peso 5
                add_edge(grafo_integrado_edges, merger, pr_author, 5.0)

            # --- GRAFO 3: Revisões e Aprovações (Peso 4) ---
            reviews = pr.get("latestReviews", {}).get("nodes", [])
            for review in reviews:
                rev_author_obj = review.get("author")
                if rev_author_obj and review.get("state") in [
                    "APPROVED",
                    "CHANGES_REQUESTED",
                ]:
                    reviewer = rev_author_obj.get("login")
                    # Grafo 3 isolado
                    add_edge(grafo3_edges, reviewer, pr_author, 1.0)
                    # Grafo Integrado aplicando Peso 4
                    add_edge(grafo_integrado_edges, reviewer, pr_author, 4.0)

        page_info = (
            res_data.get("data", {})
            .get("repository", {})
            .get("pullRequests", {})
            .get("pageInfo", {})
        )
        has_next_page = page_info.get("hasNextPage", False)
        cursor = page_info.get("endCursor")
        time.sleep(0.3)

    except Exception as e:
        print(f"Erro no lote {page_count}: {e}")
        break


# Função auxiliar para empacotar e salvar cada arquivo no padrão exigido pela sua API
def salvar_grafo_json(filename, edges_dict):
    nodes_list = [
        {"id": uid, "label": uname} for uname, uid in user_to_id_map.items()
    ]
    edges_list = [
        {"source": src, "target": tgt, "weight": w}
        for (src, tgt), w in edges_dict.items()
    ]
    with open(filename, "w", encoding="utf-8") as f:
        json.dump({"nodes": nodes_list, "edges": edges_list}, f, indent=4)
    print(f"💾 Arquivo '{filename}' salvo com {len(edges_list)} arestas.")


print("\nSeparando e gravando os subgrafos conforme o enunciado...")
salvar_grafo_json("grafo1_comentarios.json", grafo1_edges)  # [cite: 25]
salvar_grafo_json("grafo2_fechamentos.json", grafo2_edges)  # [cite: 26, 27]
salvar_grafo_json("grafo3_revisoes.json", grafo3_edges)  # [cite: 27]
salvar_grafo_json(
    "grafo_integrado.json", grafo_integrado_edges
)  # O Grafo Ponderado Final [cite: 28]