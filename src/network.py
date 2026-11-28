import os
from urllib.parse import quote

import requests

from model import Pokefruit


# Endereço base do PokefruitServer.
# No mesmo computador, o endereço padrão é localhost.
API_URL = os.getenv("POKEFRUIT_API_URL", "http://127.0.0.1:5000").rstrip("/")


def get_pokefruit_by_code(code: str) -> Pokefruit:
    url = f"{API_URL}/fetch/{quote(code, safe='')}"

    response = requests.get(url, timeout=10)

    if response.status_code == 404:
        raise ValueError("Nenhuma Pokefruit foi encontrada com esse código.")

    response.raise_for_status()
    data = response.json()

    if not isinstance(data, dict):
        raise ValueError("O servidor não retornou um objeto JSON válido.")

    return Pokefruit.from_dict(data)
