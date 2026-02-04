from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

from services.pipeline import aplicar_pipeline

app = FastAPI(title="Crypto Lab API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Metodo(BaseModel):
    tipo: str
    deslocamento: int | None = None
    chave: str | None = None


class EncryptRequest(BaseModel):
    texto: str
    metodos: List[Metodo]


class EncryptResponse(BaseModel):
    resultado: str


@app.post("/encrypt", response_model=EncryptResponse)
def encrypt(data: EncryptRequest):
    metodos = [metodo.model_dump() for metodo in data.metodos]
    resultado = aplicar_pipeline(data.texto, metodos)
    return {"resultado": resultado}