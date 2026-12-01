import csv
from experimento import Experimento
from gerador_ambiente import gerar_ambiente
from graficos import gerar_graficos


def salvar_csv(resultados, nome="resultados.csv"):
    if not resultados:
        return
    with open(nome, "w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(resultados[0].keys()))
        escritor.writeheader()
        escritor.writerows(resultados)


def imprimir_medias(resultados):
    for agente in ("reativo", "modelo"):
        linhas = [r for r in resultados if r["agente"] == agente]
        n = len(linhas)
        print(f"\nAgente {agente.title()}:")
        for coluna in ("pontuacao_medida_1", "pontuacao_medida_2"):
            media = sum(r[coluna] for r in linhas) / n
            print(f"{coluna}: {media:.2f}")
        media_mov = sum(r["movimentos"] for r in linhas) / n
        print(f"Movimentos médios: {media_mov:.2f}")


def main():
    print("=" * 50)
    print("SIMULADOR DE AGENTES ASPIRADORES")
    print("=" * 50)

    tamanho = int(input("Tamanho da matriz (ex: 5 para 5x5): "))
    execucoes = int(input("Quantidade de execuções: "))
    max_passos = int(input("Quantidade máxima de passos por execução: "))

    if tamanho < 2 or execucoes < 1 or max_passos < 1:
        raise ValueError("Informe valores positivos; matriz deve ser >= 2.")

    experimento = Experimento(max_passos)
    resultados = []

    for numero in range(1, execucoes + 1):
        grade, posicao, sujeiras, obstaculos = gerar_ambiente(tamanho)
        comparacao = experimento.comparar_agentes(grade, posicao)

        for nome in ("reativo", "modelo"):
            dados = comparacao[nome]
            resultados.append({
                "execucao": numero,
                "agente": nome,
                "tamanho": tamanho,
                "sujeiras_iniciais": sujeiras,
                "obstaculos": obstaculos,
                "posicao_inicial": str(posicao),
                **dados,
            })

        # Salvamento incremental: não perde tudo se o programa for interrompido.
        salvar_csv(resultados)
        print(f"Execução {numero}/{execucoes} concluída.")

    imprimir_medias(resultados)
    gerar_graficos("resultados.csv")
    print("\nCSV: resultados.csv")
    print("Gráficos: pasta graficos/")


if __name__ == "__main__":
    main()
