import os
from urllib.parse import quote

import requests

from model import Pokefruit


# Quando o servidor for criado, configure esta variável com a rota correta.
# Exemplo: http://127.0.0.1:8000/pokefruits/{code}
API_URL = os.getenv(
    "POKEFRUIT_API_URL",
    "http://127.0.0.1:8000/pokefruits/{code}"
)


def get_pokefruit_by_code(code: str) -> Pokefruit:
    url = API_URL.format(code=quote(code, safe=""))

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    # Permite também respostas que venham dentro de uma chave "pokefruit".
    if isinstance(data, dict) and "pokefruit" in data:
        data = data["pokefruit"]

    if not isinstance(data, dict):
        raise ValueError("O servidor não retornou um objeto JSON válido.")

    return Pokefruit.from_dict(data)
