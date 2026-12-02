from pydantic import BaseModel

class PesquisaVacina(BaseModel):
    vacina: str
    latitude: float
    longitude: float
