from pathlib import Path

import joblib
import pandas as pd


PASTA_ARTEFATOS = Path(__file__).resolve().parents[1] / "artefatos"

# Estes arquivos são carregados uma vez, quando a API inicia.
processador = joblib.load(PASTA_ARTEFATOS / "processador.joblib")
modelo = joblib.load(PASTA_ARTEFATOS / "modelo_random_forest.joblib")
# A API prevê um diamante por vez. Uma thread evita o custo de abrir várias a cada pedido.
modelo.set_params(n_jobs=1)


def prever_preco(dados: dict[str, str | float]) -> float:
    """Aplica o processamento salvo e prevê o preço de um diamante.

    :param dados: Características brutas do diamante, com os nomes usados no CSV.
    :returns: Preço previsto na mesma unidade da coluna preco do CSV.
    """
    entrada = pd.DataFrame([dados])
    entrada_processada = processador.transform(entrada)
    return float(modelo.predict(entrada_processada)[0])
