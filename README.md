# Algoritmo de Busca A* (A-Estrela)

Este projeto contém uma implementação em Python do algoritmo de busca de caminho **A\* (A-Estrela)**, um dos algoritmos de busca de caminho mais eficientes e amplamente utilizados em inteligência artificial, jogos e sistemas de navegação.

## Sobre o Algoritmo

O A* encontra o caminho mais curto entre um nó inicial e um nó de destino. Ele usa uma função de avaliação $f(n) = g(n) + h(n)$, onde:
- $g(n)$ é o custo real do caminho do nó inicial até o nó atual $n$.
- $h(n)$ é a estimativa heurística do custo do nó atual $n$ até o objetivo final. A heurística deve ser **admissível** (nunca superestimar o custo real) para garantir que o algoritmo encontre o caminho ótimo.

## Estrutura do Projeto

- [a_estrela.py](file:///home/everton/Mega/Apps%20-%20LC/algoritmo_estrela/a_estrela.py): Arquivo principal contendo a implementação do algoritmo A*.
- [test_a_estrela.py](file:///home/everton/Mega/Apps%20-%20LC/algoritmo_estrela/test_a_estrela.py): Conjunto de testes unitários validando o comportamento do algoritmo sob diferentes cenários (grafos simples, busca em grade com obstáculos e caminhos impossíveis).

## Como Executar os Testes

Para garantir que a implementação está funcionando corretamente, você pode executar o arquivo de testes unitários utilizando o Python:

```bash
python3 test_a_estrela.py
```

## Exemplo de Uso

Abaixo está um exemplo rápido de como importar e usar a função `a_estrela`:

```python
from a_estrela import a_estrela

# Defina sua função de vizinhos
def obter_vizinhos(no):
    # Deve retornar uma lista de tuplas (vizinho, custo)
    vizinhos = {
        'A': [('B', 1), ('C', 3)],
        'B': [('D', 1)],
        'C': [('D', 1)],
        'D': []
    }
    return vizinhos.get(no, [])

# Defina sua função heurística
def heuristica(no, objetivo):
    estimativas = {
        'A': 2,
        'B': 1,
        'C': 1,
        'D': 0
    }
    return estimativas.get(no, 0)

# Execute o algoritmo
caminho, custo = a_estrela(
    inicio='A',
    objetivo='D',
    vizinhos=obter_vizinhos,
    heuristica=heuristica
)

print(f"Caminho encontrado: {caminho}")  # Saída: ['A', 'B', 'D']
print(f"Custo total: {custo}")            # Saída: 2


import heapq

def a_estrela(inicio, objetivo, vizinhos, heuristica):
    """
    Implementa o algoritmo de busca A* (A-Estrela).

    O algoritmo A* encontra o caminho mais curto entre um nó inicial e um nó objetivo.
    Ele usa a fórmula f(n) = g(n) + h(n), onde:
    - g(n) é o custo real acumulado do início até o nó atual 'n'.
    - h(n) é a estimativa heurística (fornecida pela função 'heuristica') do custo de 'n' até o objetivo.
    - f(n) é o custo total estimado do caminho passando por 'n'.

    Parâmetros:
    - inicio: O estado/nó inicial (ex: uma coordenada (x, y) ou o nome de uma cidade).
    - objetivo: O estado/nó de destino.
    - vizinhos: Uma função que recebe um nó e retorna uma lista de tuplas (vizinho, custo).
    - heuristica: Uma função que estima o custo do nó atual até o objetivo.

    Retorna:
    - caminho: Uma lista de nós representando o caminho mais curto do início ao objetivo,
               ou None se não houver caminho possível.
    - g_atual: O custo total do caminho mais curto encontrado, ou float("inf") se inacessível.
    """



```
