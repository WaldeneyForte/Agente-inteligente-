import random
from collections import deque


def _todos_livres_conectados(grade, inicio):
    n = len(grade)
    livres = {
        (r, c)
        for r in range(n)
        for c in range(n)
        if grade[r][c] != -1
    }
    if not livres:
        return False

    visitados = {inicio}
    fila = deque([inicio])

    while fila:
        r, c = fila.popleft()
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            vizinho = (r + dr, c + dc)
            if vizinho in livres and vizinho not in visitados:
                visitados.add(vizinho)
                fila.append(vizinho)

    return visitados == livres


def gerar_ambiente(tamanho):
    """Gera quantidades aleatórias de sujeira/obstáculos e uma posição inicial.

    Retorna: grade, posicao_inicial, quantidade_sujeiras, quantidade_obstaculos.
    """
    if tamanho < 2:
        raise ValueError("O tamanho da matriz deve ser pelo menos 2.")

    total = tamanho * tamanho
    max_obstaculos = max(1, int(total * 0.12))
    max_sujeira = max(1, int(total * 0.25))

    # Tenta configurações até que todas as células livres sejam alcançáveis.
    for _ in range(500):
        grade = [[0 for _ in range(tamanho)] for _ in range(tamanho)]
        posicao = (random.randrange(tamanho), random.randrange(tamanho))

        quantidade_obstaculos = random.randint(
            0, min(max_obstaculos, total - 2)
        )
        quantidade_sujeiras = random.randint(
            1, min(max_sujeira, total - quantidade_obstaculos - 1)
        )

        candidatos = [
            (r, c)
            for r in range(tamanho)
            for c in range(tamanho)
            if (r, c) != posicao
        ]
        random.shuffle(candidatos)

        for r, c in candidatos[:quantidade_obstaculos]:
            grade[r][c] = -1

        if not _todos_livres_conectados(grade, posicao):
            continue

        livres = [
            (r, c)
            for r in range(tamanho)
            for c in range(tamanho)
            if grade[r][c] == 0 and (r, c) != posicao
        ]
        random.shuffle(livres)

        for r, c in livres[:quantidade_sujeiras]:
            grade[r][c] = 1

        return grade, posicao, quantidade_sujeiras, quantidade_obstaculos

    raise RuntimeError("Não foi possível gerar um ambiente conectado.")
