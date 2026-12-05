from typing import Annotated

import numpy as np
from pydantic import BaseModel, ConfigDict, Field


# O Random Forest trabalha com entradas em float32.
LIMITE_FLOAT32 = float(np.finfo(np.float32).max)
Numero = Annotated[float, Field(strict=True)]


class Diamante(BaseModel):
    """Valida os dados brutos de um diamante recebido pela API."""

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [
                {
                    "corte": "Round",
                    "cor": "E",
                    "clareza": "VVS2",
                    "peso_quilate": 0.09,
                    "laboratorio": "IGI",
                    "simetria": "Very Good",
                    "polimento": "Very Good",
                    "percentual_profundidade": 62.7,
                    "percentual_mesa": 59.0,
                    "medida_comprimento": 2.85,
                    "medida_largura": 2.87,
                    "medida_profundidade": 1.79,
                    "intensidade_fluorescencia": "None",
                }
            ]
        },
    )

    corte: str
    cor: str
    clareza: str
    peso_quilate: Numero = Field(gt=0, le=LIMITE_FLOAT32)
    laboratorio: str
    simetria: str
    polimento: str
    percentual_profundidade: Numero = Field(ge=0, le=100)
    percentual_mesa: Numero = Field(ge=0, le=100)
    medida_comprimento: Numero = Field(ge=0, le=LIMITE_FLOAT32)
    medida_largura: Numero = Field(ge=0, le=LIMITE_FLOAT32)
    medida_profundidade: Numero = Field(ge=0, le=LIMITE_FLOAT32)
    intensidade_fluorescencia: str
