import unittest
import math
from a_estrela import a_estrela

class TestAEstrela(unittest.TestCase):
    def test_caminho_simples_grafo(self):
        # Configuração de um grafo simples
        # A -> B (custo 1)
        # A -> C (custo 3)
        # B -> D (custo 1)
        # C -> D (custo 1)
        # Caminho mais curto de A para D é A -> B -> D com custo 2.
        
        grafo = {
            'A': [('B', 1), ('C', 3)],
            'B': [('D', 1)],
            'C': [('D', 1)],
            'D': []
        }
        
        def vizinhos(no):
            return grafo.get(no, [])
            
        def heuristica(no, objetivo):
            # Heurística admissível simples
            estimativas = {
                'A': 2,
                'B': 1,
                'C': 1,
                'D': 0
            }
            return estimativas.get(no, 0)
            
        caminho, custo = a_estrela('A', 'D', vizinhos, heuristica)
        self.assertEqual(caminho, ['A', 'B', 'D'])
        self.assertEqual(custo, 2)

    def test_caminho_grade_com_obstaculo(self):
        # Grade 3x3 (coordenadas de 0 a 2)
        # Início em (0, 0), Objetivo em (2, 2)
        # Obstáculo em (1, 1)
        # Heurística: Distância de Manhattan
        
        limite = 3
        obstaculos = {(1, 1)}
        
        def vizinhos(no):
            x, y = no
            vizinhos_validos = []
            # Movimentos possíveis: cima, baixo, esquerda, direita
            movimentos = [(0, 1), (0, -1), (1, 0), (-1, 0)]
            for dx, dy in movimentos:
                nx, ny = x + dx, y + dy
                if 0 <= nx < limite and 0 <= ny < limite:
                    if (nx, ny) not in obstaculos:
                        vizinhos_validos.append(((nx, ny), 1))  # Custo 1 para mover
            return vizinhos_validos
            
        def heuristica(no, objetivo):
            x1, y1 = no
            x2, y2 = objetivo
            return abs(x1 - x2) + abs(y1 - y2)
            
        caminho, custo = a_estrela((0, 0), (2, 2), vizinhos, heuristica)
        
        # Como há obstáculo em (1,1), os caminhos ótimos são:
        # (0,0) -> (0,1) -> (0,2) -> (1,2) -> (2,2) ou
        # (0,0) -> (1,0) -> (2,0) -> (2,1) -> (2,2)
        # Ambos têm custo 4.
        self.assertEqual(custo, 4)
        self.assertIsNotNone(caminho)
        self.assertEqual(caminho[0], (0, 0))
        self.assertEqual(caminho[-1], (2, 2))
        self.assertEqual(len(caminho), 5)
        # Garante que não passou pelo obstáculo
        self.assertNotIn((1, 1), caminho)

    def test_caminho_inexistente(self):
        # Início e objetivo desconectados
        grafo = {
            'A': [('B', 1)],
            'B': [],
            'C': []
        }
        
        def vizinhos(no):
            return grafo.get(no, [])
            
        def heuristica(no, objetivo):
            return 0
            
        caminho, custo = a_estrela('A', 'C', vizinhos, heuristica)
        self.assertIsNone(caminho)
        self.assertEqual(custo, float('inf'))

if __name__ == '__main__':
    unittest.main()
