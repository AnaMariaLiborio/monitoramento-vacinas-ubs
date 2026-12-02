from fastapi import FastAPI
from models.pesquisa import PesquisaVacina

app = FastAPI()

@app.post("/buscar-vacina")
def buscar_vacina(pesquisa: PesquisaVacina):

    return {
        "vacina": pesquisa.vacina,
        "latitude": pesquisa.latitude,
        "longitude": pesquisa.longitude
    }
