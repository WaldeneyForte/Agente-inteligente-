class Ambiente:
    """Ambiente determinístico; grade: 0=limpo, 1=sujo, -1=obstáculo."""

    def __init__(self, tamanho, grade, posicao_agente):
        self.tamanho = tamanho
        self.grade = [linha[:] for linha in grade]
        self.posicao_agente = tuple(posicao_agente)

    def posicao_livre(self, linha, coluna):
        if not (0 <= linha < self.tamanho and 0 <= coluna < self.tamanho):
            return False
        return self.grade[linha][coluna] != -1

    def perceber(self):
        linha, coluna = self.posicao_agente
        return {
            "sujo": self.grade[linha][coluna] == 1,
            "cima_livre": self.posicao_livre(linha - 1, coluna),
            "baixo_livre": self.posicao_livre(linha + 1, coluna),
            "esquerda_livre": self.posicao_livre(linha, coluna - 1),
            "direita_livre": self.posicao_livre(linha, coluna + 1),
        }

    def executar_acao(self, acao):
        linha, coluna = self.posicao_agente

        if acao == "ASPIRAR":
            if self.grade[linha][coluna] == 1:
                self.grade[linha][coluna] = 0
                return {"limpou": True, "moveu": False}
            return {"limpou": False, "moveu": False}

        movimentos = {
            "CIMA": (-1, 0),
            "BAIXO": (1, 0),
            "ESQUERDA": (0, -1),
            "DIREITA": (0, 1),
        }

        if acao in movimentos:
            dl, dc = movimentos[acao]
            nova_linha, nova_coluna = linha + dl, coluna + dc
            if self.posicao_livre(nova_linha, nova_coluna):
                self.posicao_agente = (nova_linha, nova_coluna)
                return {"limpou": False, "moveu": True}

        return {"limpou": False, "moveu": False}

    def contar_quadrados_limpos(self):
        return sum(
            celula == 0
            for linha in self.grade
            for celula in linha
            if celula != -1
        )

    def contar_sujeira(self):
        return sum(celula == 1 for linha in self.grade for celula in linha)
