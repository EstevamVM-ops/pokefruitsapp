import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database
from model import Pokefruit


class PokefruitDatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "test.db"
        self.path_patcher = patch.object(database, "DATABASE_PATH", self.database_path)
        self.path_patcher.start()
        database.create_table()

    def tearDown(self):
        self.path_patcher.stop()
        self.temp_dir.cleanup()

    def make_pokefruit(self, name="Bananachu"):
        return Pokefruit(
            id=1,
            url_image="https://example.com/image.png",
            code="abc123",
            name=name,
            type=["Electric"],
            weight_g=6000,
            height_cm=400,
            weakness=["Ground"],
            strength=[],
            evolution=None,
            voice="",
        )

    def test_save_and_get_pokefruit(self):
        original = self.make_pokefruit()

        database.save_pokefruit(original)
        saved = database.get_pokefruit("abc123")

        self.assertIsNotNone(saved)
        self.assertEqual(saved.name, "Bananachu")
        self.assertEqual(saved.type, ["Electric"])
        self.assertEqual(saved.weakness, ["Ground"])

    def test_save_updates_existing_code(self):
        database.save_pokefruit(self.make_pokefruit())
        database.save_pokefruit(self.make_pokefruit(name="Bananachu 2"))

        saved = database.get_pokefruit("abc123")

        self.assertEqual(saved.name, "Bananachu 2")

    def test_unknown_code_returns_none(self):
        self.assertIsNone(database.get_pokefruit("missing"))


if __name__ == "__main__":
    unittest.main()
