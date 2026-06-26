import heapq

def a_estrela(inicio, objetivo, vizinhos, heuristica):
    """
    Implementa o algoritmo de busca A* (A-Estrela).

    Parâmetros:
    - inicio: O estado/nó inicial.
    - objetivo: O estado/nó de destino.
    - vizinhos: Uma função que recebe um nó e retorna uma lista de tuplas (vizinho, custo).
    - heuristica: Uma função que estima o custo do nó atual até o objetivo.

    Retorna:
    - caminho: Uma lista de nós representando o caminho mais curto de inicio a objetivo, ou None se não houver caminho.
    - g_atual: O custo total do caminho mais curto, ou float("inf") se não houver caminho.
    """
    heap = []
    # O heap armazena tuplas (f_score, g_score, nó)
    heapq.heappush(heap, (heuristica(inicio, objetivo), 0, inicio))

    came_from = {}
    g_score = {inicio: 0}
    visitados = set()

    while heap:
        f_atual, g_atual, atual = heapq.heappop(heap)

        if atual in visitados:
            continue
        visitados.add(atual)

        if atual == objetivo:
            caminho = [atual]
            while atual in came_from:
                atual = came_from[atual]
                caminho.append(atual)
            caminho.reverse()
            return caminho, g_atual

        for vizinho, custo in vizinhos(atual):
            novo_g = g_atual + custo

            if vizinho not in g_score or novo_g < g_score[vizinho]:
                g_score[vizinho] = novo_g
                came_from[vizinho] = atual
                novo_f = novo_g + heuristica(vizinho, objetivo)
                heapq.heappush(heap, (novo_f, novo_g, vizinho))

    return None, float("inf")
