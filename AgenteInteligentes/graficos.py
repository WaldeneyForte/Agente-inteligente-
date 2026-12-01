import os
import pandas as pd
import matplotlib.pyplot as plt


def gerar_graficos(arquivo_csv="resultados.csv"):
    df = pd.read_csv(arquivo_csv)
    os.makedirs("graficos", exist_ok=True)

    medias = df.groupby("agente")[
        ["pontuacao_medida_1", "pontuacao_medida_2"]
    ].mean()
    medias.plot(kind="bar")
    plt.title("Pontuação média dos agentes")
    plt.ylabel("Pontuação média")
    plt.xlabel("Agente")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("graficos/pontuacao_media.png")
    plt.close()

    df.groupby("agente")["movimentos"].mean().plot(kind="bar")
    plt.title("Média de movimentos por agente")
    plt.ylabel("Movimentos médios")
    plt.xlabel("Agente")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("graficos/movimentos.png")
    plt.close()

    df.groupby("agente")["aspiracoes"].mean().plot(kind="bar")
    plt.title("Média de sujeiras aspiradas")
    plt.ylabel("Limpezas médias")
    plt.xlabel("Agente")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("graficos/limpezas.png")
    plt.close()

    tabela = df.pivot(
        index="execucao",
        columns="agente",
        values="pontuacao_medida_1"
    )
    tabela.plot(kind="line", marker="o", markersize=3)
    plt.title("Medida 1 por execução")
    plt.ylabel("Sujeiras limpas")
    plt.xlabel("Execução")
    plt.tight_layout()
    plt.savefig("graficos/medida1_por_execucao.png")
    plt.close()
