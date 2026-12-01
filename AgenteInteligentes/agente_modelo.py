class AgenteModelo:
    """Agente com mapa interno e exploração em profundidade (DFS)."""

    def __init__(self):
        self.posicao = (0, 0)  # coordenadas internas relativas ao início
        self.visitados = {self.posicao}
        self.pais = {}
        self.mapa = {self.posicao: "livre"}
        self.ordem = ["CIMA", "DIREITA", "BAIXO", "ESQUERDA"]
        self.delta = {
            "CIMA": (-1, 0),
            "BAIXO": (1, 0),
            "ESQUERDA": (0, -1),
            "DIREITA": (0, 1),
        }

    def escolher_acao(self, percepcao):
        atual = self.posicao
        self.mapa[atual] = "sujo" if percepcao["sujo"] else "limpo"

        if percepcao["sujo"]:
            return "ASPIRAR"

        livres = {
            "CIMA": percepcao["cima_livre"],
            "BAIXO": percepcao["baixo_livre"],
            "ESQUERDA": percepcao["esquerda_livre"],
            "DIREITA": percepcao["direita_livre"],
        }

        # Registra paredes/obstáculos percebidos e escolhe um vizinho novo.
        for acao, permitido in livres.items():
            dl, dc = self.delta[acao]
            vizinho = (atual[0] + dl, atual[1] + dc)
            if not permitido:
                self.mapa[vizinho] = "bloqueado"

        for acao in self.ordem:
            if not livres[acao]:
                continue
            dl, dc = self.delta[acao]
            vizinho = (atual[0] + dl, atual[1] + dc)
            if vizinho not in self.visitados:
                self.visitados.add(vizinho)
                self.pais[vizinho] = atual
                self.posicao = vizinho
                return acao

        # Sem vizinho novo: volta ao pai pela trilha registrada.
        if atual in self.pais:
            pai = self.pais[atual]
            diferenca = (pai[0] - atual[0], pai[1] - atual[1])
            for acao, delta in self.delta.items():
                if delta == diferenca:
                    self.posicao = pai
                    return acao

        return "PARADO"
