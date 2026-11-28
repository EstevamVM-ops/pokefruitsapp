from dataclasses import dataclass
from typing import Any


@dataclass
class Pokefruit:
    id: int
    url_image: str
    code: str
    name: str
    type: list[str]
    weight_g: int
    height_cm: int
    weakness: list[str]
    strength: list[str]
    evolution: str | None
    voice: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Pokefruit":
        return cls(
            id=int(data["id"]),
            url_image=str(data.get("url_image", "")),
            code=str(data["code"]),
            name=str(data["name"]),
            type=list(data.get("type", [])),
            weight_g=int(data.get("weight_g", 0)),
            height_cm=int(data.get("height_cm", 0)),
            weakness=list(data.get("weakness", [])),
            strength=list(data.get("strength", [])),
            evolution=data.get("evolution"),
            voice=str(data.get("voice", "")),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "url_image": self.url_image,
            "code": self.code,
            "name": self.name,
            "type": self.type,
            "weight_g": self.weight_g,
            "height_cm": self.height_cm,
            "weakness": self.weakness,
            "strength": self.strength,
            "evolution": self.evolution,
            "voice": self.voice,
        }
