import os
from urllib.parse import quote

import requests

from model import Pokefruit


# Endereço base do PokefruitServer.
# No mesmo computador, o endereço padrão é localhost.
API_URL = os.getenv("POKEFRUIT_API_URL", "http://127.0.0.1:5000").rstrip("/")


def get_pokefruit_by_code(code: str) -> Pokefruit:
    if not code:
        raise ValueError("O código da Pokefruit está vazio.")

    url = f"{API_URL}/fetch/{quote(code, safe='')}"

    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.ConnectionError:
        raise ConnectionError(
            "Não foi possível conectar ao PokefruitServer. "
            "Verifique se o servidor está iniciado."
        )
    except requests.exceptions.Timeout:
        raise TimeoutError("O PokefruitServer demorou muito para responder.")

    if response.status_code == 404:
        raise ValueError("Nenhuma Pokefruit foi encontrada com esse código.")

    response.raise_for_status()

    try:
        data = response.json()
    except ValueError:
        raise ValueError("O servidor não retornou um JSON válido.")

    if not isinstance(data, dict):
        raise ValueError("O servidor não retornou os dados esperados.")

    return Pokefruit.from_dict(data)
