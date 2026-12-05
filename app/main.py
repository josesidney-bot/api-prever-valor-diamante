from fastapi import FastAPI

from app.esquemas import Diamante
from app.previsao import prever_preco


app = FastAPI(title="API de previsão de preço de diamantes")


@app.get("/health", summary="Verificar a API")
def verificar_api() -> dict[str, str]:
    """Informa se a API está disponível.

    :returns: Status da API.
    """
    return {"status": "ok"}


@app.post("/predict", summary="Prever o preço")
def prever(diamante: Diamante) -> dict[str, float]:
    """Prevê o preço a partir das características do diamante.

    :param diamante: Características brutas enviadas em JSON.
    :returns: Preço previsto na mesma unidade da coluna preco do CSV.
    """
    return {"preco_previsto": prever_preco(diamante.model_dump())}
