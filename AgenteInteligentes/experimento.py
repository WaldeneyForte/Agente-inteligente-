from ambiente import Ambiente
from agente import AgenteReativo
from agente_modelo import AgenteModelo


class Experimento:
    def __init__(self, max_passos=100):
        self.max_passos = max_passos

    def executar_agente(self, grade, posicao, agente):
        ambiente = Ambiente(len(grade), grade, posicao)
        m1 = 0
        m2 = 0
        movimentos = 0
        aspiracoes = 0

        for _ in range(self.max_passos):
            percepcao = ambiente.perceber()
            acao = agente.escolher_acao(percepcao)
            resultado = ambiente.executar_acao(acao)

            if resultado["limpou"]:
                m1 += 1
                m2 += 1
                aspiracoes += 1

            if resultado["moveu"]:
                movimentos += 1
                m2 -= 1

        return {
            "pontuacao_medida_1": m1,
            "pontuacao_medida_2": m2,
            "movimentos": movimentos,
            "aspiracoes": aspiracoes,
            "passos": self.max_passos,
            "quadrados_limpos_final": ambiente.contar_quadrados_limpos(),
            "sujeira_restante": ambiente.contar_sujeira(),
        }

    def comparar_agentes(self, grade, posicao):
        # Cada agente recebe uma cópia da mesma configuração inicial.
        reativo = self.executar_agente(
            grade, posicao, AgenteReativo()
        )
        modelo = self.executar_agente(
            grade, posicao, AgenteModelo()
        )
        return {"reativo": reativo, "modelo": modelo}
