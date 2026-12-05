from typing import Annotated

import numpy as np
from pydantic import BaseModel, ConfigDict, Field


# O Random Forest trabalha com entradas em float32.
LIMITE_FLOAT32 = float(np.finfo(np.float32).max)
Numero = Annotated[float, Field(strict=True)]


class Diamante(BaseModel):
    """Valida os dados brutos de um diamante recebido pela API."""

    model_config = ConfigDict(extra="forbid")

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
