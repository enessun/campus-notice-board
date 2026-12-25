import json
import os
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

from app import config, logs, server


class AppTests(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        config.DB_PATH = os.path.join(self.folder.name, "test.db")
        config.PORT = 0
        config.OWNER = "Test Student"
        self.app = server.create()
        self.address = f"http://127.0.0.1:{self.app.server_port}"
        threading.Thread(target=self.app.serve_forever).start()

    def tearDown(self):
        self.app.shutdown()
        self.app.server_close()
        self.folder.cleanup()

    def call(self, method, path, body=None):
        if body is not None:
            body = body.encode()
        request = urllib.request.Request(self.address + path, data=body, method=method)
        try:
            with urllib.request.urlopen(request) as answer:
                return answer.status, answer.read().decode()
        except urllib.error.HTTPError as error:
            with error:
                return error.code, error.read().decode()

    def add(self, **notice):
        return self.call("POST", "/api/notices", json.dumps(notice))

    def test_page_opens(self):
        status, text = self.call("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn("Campus Notice Board", text)

    def test_health(self):
        self.assertEqual(self.call("GET", "/healthz")[0], 200)

    def test_database_is_ready(self):
        self.assertEqual(self.call("GET", "/readyz")[0], 200)

    def test_version_shows_owner(self):
        self.assertIn("Test Student", self.call("GET", "/version")[1])

    def test_add_and_list(self):
        self.assertEqual(self.add(title="Exam", body="Room B204")[0], 201)
        self.assertIn("Room B204", self.call("GET", "/api/notices")[1])

    def test_delete(self):
        self.add(title="Exam", body="Room B204")
        self.assertEqual(self.call("DELETE", "/api/notices/1")[0], 204)
        self.assertNotIn("Exam", self.call("GET", "/api/notices")[1])

    def test_delete_missing_notice(self):
        self.assertEqual(self.call("DELETE", "/api/notices/99")[0], 404)

    def test_title_is_required(self):
        self.assertEqual(self.add(title="", body="Room B204")[0], 400)

    def test_unknown_category(self):
        self.assertEqual(self.add(title="Exam", body="B204", category="food")[0], 400)

    def test_wrong_json(self):
        self.assertEqual(self.call("POST", "/api/notices", "hello")[0], 400)

    def test_unknown_address(self):
        self.assertEqual(self.call("GET", "/yok")[0], 404)

    def test_metrics(self):
        self.call("GET", "/yok")
        text = self.call("GET", "/metrics")[1]
        self.assertIn('http_requests_total{route="unknown",status="404"}', text)

    def test_log_levels(self):
        self.assertEqual(logs.level_for(200), "INFO")
        self.assertEqual(logs.level_for(404), "WARNING")
        self.assertEqual(logs.level_for(503), "ERROR")


if __name__ == "__main__":
    unittest.main()
