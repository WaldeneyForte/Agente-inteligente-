import random


class AgenteReativo:
    """Agente sem memória: reage somente à percepção atual."""

    def escolher_acao(self, percepcao):
        if percepcao["sujo"]:
            return "ASPIRAR"

        movimentos = []
        if percepcao["cima_livre"]:
            movimentos.append("CIMA")
        if percepcao["baixo_livre"]:
            movimentos.append("BAIXO")
        if percepcao["esquerda_livre"]:
            movimentos.append("ESQUERDA")
        if percepcao["direita_livre"]:
            movimentos.append("DIREITA")
        return random.choice(movimentos) if movimentos else "PARADO"
