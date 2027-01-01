import os
import tempfile
import unittest

os.environ["SQLITE_PATH"] = os.path.join(tempfile.gettempdir(), "careers-test.db")
if os.path.exists(os.environ["SQLITE_PATH"]):
    os.remove(os.environ["SQLITE_PATH"])

from app import app  # noqa: E402


class CareersTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_lists_seeded_jobs(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Cloud Engineer", response.data)
        self.assertIn(b"Open Positions", response.data)

    def test_jobs_api(self):
        response = self.client.get("/api/jobs")
        self.assertEqual(response.status_code, 200)
        jobs = response.get_json()
        self.assertGreaterEqual(len(jobs), 4)
        self.assertIn("title", jobs[0])

    def test_apply_saves_and_thanks(self):
        response = self.client.post(
            "/apply/1",
            data={
                "name": "Amina Otieno",
                "email": "amina@example.com",
                "phone": "0700000000",
                "cover_letter": "I would like to join the team.",
            },
            content_type="multipart/form-data",
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Amina Otieno", response.data)

    def test_unknown_job(self):
        response = self.client.get("/apply/999")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
