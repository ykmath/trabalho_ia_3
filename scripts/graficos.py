"""
    python scripts/graficos.py
Saída:
    relatorio/figuras/svr_01_comparacao_metricas.png
    relatorio/figuras/svr_02_real_vs_previsto.png
    relatorio/figuras/svr_03_residuos.png
    relatorio/figuras/svr_04_vetores_suporte.png
"""

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

from svm import treinar_modelo, calcular_metricas

PASTA_RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO_DADOS = PASTA_RAIZ / "dados" / "dados_pre_processado.csv"
PASTA_GRAFICOS = PASTA_RAIZ / "relatorio" / "figuras"
ALVO = "kwh"

sns.set_theme(style="whitegrid", context="notebook")
DPI = 150


def salvar_grafico(nome):
    caminho = PASTA_GRAFICOS / nome
    plt.tight_layout()
    plt.savefig(caminho, dpi=DPI, bbox_inches="tight")
    plt.close()
    print(f"Gráfico salvo: {caminho}")


def treinar_regressao_linear():
    # Mesmo modelo e mesma divisão treino/teste do Trabalho 2
    df = pd.read_csv(ARQUIVO_DADOS)
    X = df.drop(columns=[ALVO])
    y = df[ALVO]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    modelo = LinearRegression()
    modelo.fit(X_train, y_train)
    y_pred_test = modelo.predict(X_test)

    return {
        "y_test": y_test,
        "y_pred_test": y_pred_test,
        "metricas": {"teste": calcular_metricas(y_test, y_pred_test)},
    }


def grafico_metricas(modelos):
    titulos = {"R2": "R²", "MAE": "MAE (kWh)", "RMSE": "RMSE (kWh)"}
    cores = [cor for _, _, cor in modelos]

    fig, eixos = plt.subplots(1, 3, figsize=(14, 4.5))
    for ax, metrica in zip(eixos, titulos):
        valores = [r["metricas"]["teste"][metrica] for _, r, _ in modelos]
        ax.bar(["Linear", "SVR"], valores, color=cores, width=0.5)

        for i, valor in enumerate(valores):
            texto = f"{valor:.4f}" if metrica == "R2" else f"{valor:.2f}"
            ax.text(i, valor, texto, ha="center", va="bottom")

        ax.set_ylim(0, max(valores) * 1.15)
        ax.set_title(titulos[metrica])

    fig.suptitle("Métricas no conjunto de teste")
    salvar_grafico("svr_01_comparacao_metricas.png")


def grafico_real_vs_previsto(modelos):
    fig, eixos = plt.subplots(1, 2, figsize=(14, 6), sharex=True, sharey=True)

    for ax, (titulo, r, cor) in zip(eixos, modelos):
        y_real = np.asarray(r["y_test"])
        y_previsto = np.asarray(r["y_pred_test"])
        maximo = max(y_real.max(), y_previsto.max())

        ax.scatter(y_real, y_previsto, alpha=0.4, s=15, color=cor)
        ax.plot([0, maximo], [0, maximo], "k--", linewidth=2, label="Previsão perfeita")

        m = r["metricas"]["teste"]
        ax.set_title(
            f"{titulo}\n"
            f"R² = {m['R2']:.3f} | MAE = {m['MAE']:.1f} kWh | RMSE = {m['RMSE']:.1f} kWh"
        )
        ax.set_xlabel("Consumo real (kWh)")
        ax.legend()

    eixos[0].set_ylabel("Consumo previsto (kWh)")
    fig.suptitle("Valores reais × valores previstos (conjunto de teste)")
    salvar_grafico("svr_02_real_vs_previsto.png")


def grafico_residuos(modelos):
    fig, eixos = plt.subplots(1, 2, figsize=(14, 5), sharex=True, sharey=True)

    for ax, (titulo, r, cor) in zip(eixos, modelos):
        y_previsto = np.asarray(r["y_pred_test"])
        residuos = np.asarray(r["y_test"]) - y_previsto

        ax.scatter(y_previsto, residuos, alpha=0.4, s=15, color=cor)
        ax.axhline(0, color="k", linestyle="--", linewidth=2)
        ax.set_title(titulo)
        ax.set_xlabel("Consumo previsto (kWh)")

    eixos[0].set_ylabel("Resíduo: real − previsto (kWh)")
    fig.suptitle("Resíduos em função do valor previsto (conjunto de teste)")
    salvar_grafico("svr_03_residuos.png")


def grafico_vetores_suporte(svr):
    # Igual ao Lab 13: f(x) em linha cheia, margem tracejada e vetores de suporte circulados.
    # No SVR a margem é o tubo f(x) ± epsilon.
    modelo_svr = svr["modelo"][-1]  # o SVR é o último passo do pipeline
    epsilon = modelo_svr.epsilon

    previsto = svr["y_pred_train"]
    residuos = svr["y_train"].values - previsto

    # support_ guarda a posição de cada vetor de suporte no treino
    vetores = modelo_svr.support_
    print(f"Vetores de suporte: {len(vetores)} de {len(residuos)} domicílios de treino")

    plt.figure(figsize=(11, 6))
    plt.scatter(
        previsto, residuos, s=15, color="tab:orange", label="Domicílio de treino"
    )
    plt.scatter(
        previsto[vetores],
        residuos[vetores],
        s=80,
        facecolors="none",
        edgecolors="k",
        linewidth=1,
        label="Vetor de suporte",
    )
    plt.axhline(0, color="k", linestyle="-", label="f(x)")
    plt.axhline(epsilon, color="k", linestyle="--", label="f(x) ± ε")
    plt.axhline(-epsilon, color="k", linestyle="--")

    # Só perto do tubo: na escala inteira o tubo não aparece
    plt.ylim(-150, 150)

    plt.title(
        f"Vetores de suporte: {len(vetores)} de {len(residuos)} domicílios de treino"
    )
    plt.xlabel("Consumo previsto (kWh)")
    plt.ylabel("Resíduo: real − previsto (kWh)")
    plt.legend(loc="upper left", bbox_to_anchor=(1.01, 1))
    salvar_grafico("svr_04_vetores_suporte.png")


def main():
    PASTA_GRAFICOS.mkdir(parents=True, exist_ok=True)

    print("Treinando a regressão linear...")
    linear = treinar_regressao_linear()
    print("Treinando o SVR...")
    svr = treinar_modelo()

    modelos = [
        ("Regressão linear (T2)", linear, "tab:blue"),
        ("SVR (T3)", svr, "tab:orange"),
    ]

    for titulo, r, _ in modelos:
        m = r["metricas"]["teste"]
        print(
            f"{titulo}: R² = {m['R2']:.4f} | MAE = {m['MAE']:.2f} | RMSE = {m['RMSE']:.2f}"
        )

    grafico_metricas(modelos)
    grafico_real_vs_previsto(modelos)
    grafico_residuos(modelos)
    grafico_vetores_suporte(svr)

    m = svr["metricas"]["treino"]
    print(
        f"Valor de Treino: R² = {m['R2']:.4f} | MAE = {m['MAE']:.2f} | RMSE = {m['RMSE']:.2f}"
    )

    m = treinar_modelo(validar=True)["metricas"]
    print("Validação cruzada: ", m["cv_r2_media"], m["cv_r2_desvio"])


if __name__ == "__main__":
    main()
