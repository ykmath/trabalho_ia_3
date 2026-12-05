
"""
Support Vector Regression (SVR) - Previsão de consumo de energia elétrica residencial (kWh)

Uso:
    python svm.py

Para a criação dos gráficos, basta importar:
    from svm import treinar_modelo
    r = treinar_modelo()

Para executar com validação cruzada:
    r = treinar_modelo(validar=True)
"""

import numpy as np
import pandas as pd

from pathlib import Path

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import RobustScaler
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split

DIRETORIO_SCRIPT = Path(__file__).resolve().parent
DIRETORIO_PROJETO = DIRETORIO_SCRIPT.parent

ARQUIVO = DIRETORIO_PROJETO / "dados" / "dados_pre_processado.csv"
ARQUIVO_RESULTADOS = DIRETORIO_PROJETO / "dados" / "resultados_svr.csv"

ALVO = "kwh"
TEST_SIZE = 0.2
SEED = 42

def calcular_metricas(y_real, y_pred):
    mse = mean_squared_error(y_real, y_pred)

    return {
        "R2": r2_score(y_real, y_pred),
        "MAE": mean_absolute_error(y_real, y_pred),
        "MSE": mse,
        "RMSE": np.sqrt(mse),
    }

def criar_modelo():
    return make_pipeline(
        RobustScaler(),
        SVR(
            kernel="rbf",
            C=2000,
            epsilon=20,
            gamma="auto",
        ),
    )

def treinar_modelo(caminho=ARQUIVO, validar=False):
    df = pd.read_csv(caminho)

    X = df.drop(columns=[ALVO])
    y = df[ALVO]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=SEED
    )

    modelo = criar_modelo()
    modelo.fit(X_train, y_train)

    y_pred_train = modelo.predict(X_train)
    y_pred_test = modelo.predict(X_test)

    # Validação cruzada opcional
    if validar:
        cv = cross_val_score(
            criar_modelo(), X_train, y_train, cv=5, scoring="r2"
        )

        cv_media = cv.mean()
        cv_desvio = cv.std()
    else:
        cv_media = None
        cv_desvio = None

    return {
        "modelo": modelo,
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "y_pred_train": y_pred_train,
        "y_pred_test": y_pred_test,
        "metricas": {
            "treino": calcular_metricas(y_train, y_pred_train),
            "teste": calcular_metricas(y_test, y_pred_test),
            "cv_r2_media": cv_media,
            "cv_r2_desvio": cv_desvio,
        },
        "parametros": {
            "kernel": "rbf",
            "C": 2000,
            "epsilon": 20,
            "gamma": "auto",
            "scaler": "RobustScaler",
        },
    }

if __name__ == "__main__":

    # Altere para True caso queira executar a validação cruzada
    r = treinar_modelo(validar=False)

    m = r["metricas"]

    print("=" * 60)
    print("MÉTRICAS")
    print("=" * 60)

    print(f"{'':14}{'Treino':>14}{'Teste':>14}")

    for nome in ["R2", "MAE", "MSE", "RMSE"]:
        print(
            f"{nome:14}"
            f"{m['treino'][nome]:>14.4f}"
            f"{m['teste'][nome]:>14.4f}"
        )

    if m["cv_r2_media"] is not None:
        print(
            f"\nValidação cruzada (5 folds) R²: "
            f"{m['cv_r2_media']:.4f} ± {m['cv_r2_desvio']:.4f}"
        )

    print("\n" + "=" * 60)
    print("PARÂMETROS DO MODELO")
    print("=" * 60)

    for nome, valor in r["parametros"].items():
        print(f"{nome}: {valor}")

    # Salvar previsões para utilização nos gráficos
    resultados = pd.DataFrame({
        "real": r["y_test"].values,
        "previsto": r["y_pred_test"],
    })

    resultados.to_csv(ARQUIVO_RESULTADOS, index=False)

    print(f"\nResultados salvos em: {ARQUIVO_RESULTADOS}")
