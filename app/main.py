from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.esquemas import Diamante
from app.previsao import prever_preco


app = FastAPI(title="API de previsão de preço de diamantes")


@app.exception_handler(RequestValidationError)
async def responder_erro_de_entrada(
    requisicao: Request, erro: RequestValidationError
) -> JSONResponse:
    """Retorna a lista de campos inválidos com o código HTTP 422.

    :param requisicao: Requisição que contém os dados inválidos.
    :param erro: Erro com os detalhes da validação do FastAPI.
    :returns: JSON com a localização, a mensagem e o tipo de cada erro.
    """
    # Devolve os detalhes do erro sem repetir o valor enviado.
    detalhes = [
        {"loc": item["loc"], "msg": item["msg"], "type": item["type"]}
        for item in erro.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": detalhes})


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
