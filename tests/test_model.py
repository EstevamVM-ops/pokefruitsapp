import unittest

from model import Pokefruit


class PokefruitModelTests(unittest.TestCase):
    def test_from_dict_and_to_dict(self):
        data = {
            "id": 1,
            "url_image": "https://example.com/bananachu.png",
            "code": "abc123",
            "name": "Bananachu",
            "type": ["Electric"],
            "weight_g": 6000,
            "height_cm": 400,
            "weakness": ["Ground"],
            "strength": ["Water"],
            "evolution": None,
            "voice": "",
        }

        pokefruit = Pokefruit.from_dict(data)

        self.assertEqual(pokefruit.name, "Bananachu")
        self.assertEqual(pokefruit.code, "abc123")
        self.assertEqual(pokefruit.to_dict(), data)

    def test_optional_fields_receive_defaults(self):
        data = {
            "id": 2,
            "code": "xyz789",
            "name": "Testefruit",
        }

        pokefruit = Pokefruit.from_dict(data)

        self.assertEqual(pokefruit.type, [])
        self.assertEqual(pokefruit.weight_g, 0)
        self.assertEqual(pokefruit.height_cm, 0)
        self.assertEqual(pokefruit.weakness, [])
        self.assertEqual(pokefruit.strength, [])
        self.assertEqual(pokefruit.voice, "")


if __name__ == "__main__":
    unittest.main()
