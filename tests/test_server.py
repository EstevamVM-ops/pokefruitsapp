import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pokefruitserver import app as server


class PokefruitServerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "data.json"
        self.data = [
            {
                "id": 1,
                "code": "abc123",
                "name": "Bananachu",
            }
        ]
        self.data_file.write_text(
            json.dumps(self.data),
            encoding="utf-8",
        )
        self.path_patcher = patch.object(server, "DATA_FILE", self.data_file)
        self.path_patcher.start()
        self.client = server.app.test_client()

    def tearDown(self):
        self.path_patcher.stop()
        self.temp_dir.cleanup()

    def test_server_status_route(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("message", response.get_json())

    def test_list_pokefruits(self):
        response = self.client.get("/pokefruits")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), self.data)

    def test_fetch_existing_pokefruit(self):
        response = self.client.get("/fetch/abc123")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["name"], "Bananachu")

    def test_fetch_unknown_code_returns_404(self):
        response = self.client.get("/fetch/missing")

        self.assertEqual(response.status_code, 404)

    def test_invalid_database_returns_500(self):
        self.data_file.write_text('{"not": "a list"}', encoding="utf-8")

        response = self.client.get("/fetch/abc123")

        self.assertEqual(response.status_code, 500)

    def test_list_invalid_database_returns_500(self):
        self.data_file.write_text('{"not": "a list"}', encoding="utf-8")

        response = self.client.get("/pokefruits")

        self.assertEqual(response.status_code, 500)


if __name__ == "__main__":
    unittest.main()
