import json
import sqlite3
from pathlib import Path

from model import Pokefruit


DATABASE_PATH = Path(__file__).resolve().parent.parent / "pokefruits.db"


def connect():
    return sqlite3.connect(DATABASE_PATH)


def create_table():
    with connect() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS pokefruits (
                id INTEGER PRIMARY KEY,
                url_image TEXT,
                code TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                type TEXT,
                weight_g INTEGER,
                height_cm INTEGER,
                weakness TEXT,
                strength TEXT,
                evolution TEXT,
                voice TEXT
            )
        """)


def save_pokefruit(pokefruit: Pokefruit):
    data = pokefruit.to_dict()

    with connect() as connection:
        connection.execute("""
            INSERT OR REPLACE INTO pokefruits (
                id, url_image, code, name, type, weight_g, height_cm,
                weakness, strength, evolution, voice
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["id"],
            data["url_image"],
            data["code"],
            data["name"],
            json.dumps(data["type"], ensure_ascii=False),
            data["weight_g"],
            data["height_cm"],
            json.dumps(data["weakness"], ensure_ascii=False),
            json.dumps(data["strength"], ensure_ascii=False),
            data["evolution"],
            data["voice"],
        ))


def get_pokefruit(code: str) -> Pokefruit | None:
    with connect() as connection:
        row = connection.execute(
            "SELECT * FROM pokefruits WHERE code = ?", (code,)
        ).fetchone()

    if row is None:
        return None

    return Pokefruit(
        id=row[0],
        url_image=row[1] or "",
        code=row[2],
        name=row[3],
        type=json.loads(row[4] or "[]"),
        weight_g=row[5] or 0,
        height_cm=row[6] or 0,
        weakness=json.loads(row[7] or "[]"),
        strength=json.loads(row[8] or "[]"),
        evolution=row[9],
        voice=row[10] or "",
    )
