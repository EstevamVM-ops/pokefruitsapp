import json
from pathlib import Path

from flask import Flask, jsonify

app = Flask(__name__)
DATA_FILE = Path(__file__).resolve().parent / "data.json"


def load_database():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


@app.get("/")
def index():
    return jsonify({"message": "PokefruitServer está funcionando."}), 200


@app.get("/fetch/<code>")
def fetch_pokefruit(code):
    try:
        pokefruits = load_database()
    except (OSError, json.JSONDecodeError):
        return jsonify({"error": "Não foi possível carregar o banco de dados."}), 500

    for pokefruit in pokefruits:
        if pokefruit.get("code") == code:
            return jsonify(pokefruit), 200

    return jsonify({"error": "Pokefruit não encontrada."}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
