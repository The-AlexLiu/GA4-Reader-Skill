import os
import unittest
from unittest.mock import MagicMock, patch

os.environ["GA4_PROPERTY_NAME"] = "properties/123456789"
os.environ["GA4_READER_TOKEN"] = "test-token"

from main import app  # noqa: E402


class ReaderApiTest(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["property"], "properties/123456789")

    def test_report_rejects_missing_token(self):
        response = self.client.post("/v1/report", json={})
        self.assertEqual(response.status_code, 401)

    def test_report_rejects_invalid_dates(self):
        response = self.client.post(
            "/v1/report",
            headers={"X-GA4-READER-TOKEN": "test-token"},
            json={"dateRanges": [{"startDate": "bad", "endDate": "today"}]},
        )
        self.assertEqual(response.status_code, 400)

    @patch("main.analytics_session")
    def test_report_cannot_override_property(self, session_factory):
        upstream = MagicMock(status_code=200, content=b"{}")
        upstream.json.return_value = {"rowCount": 0}
        session_factory.return_value.post.return_value = upstream
        response = self.client.post(
            "/v1/report",
            headers={"X-GA4-READER-TOKEN": "test-token"},
            json={
                "property": "properties/999",
                "dateRanges": [
                    {"startDate": "2026-08-01", "endDate": "2026-08-02"}
                ],
                "metrics": [{"name": "sessions"}],
            },
        )
        self.assertEqual(response.status_code, 200)
        url = session_factory.return_value.post.call_args.args[0]
        payload = session_factory.return_value.post.call_args.kwargs["json"]
        self.assertIn("properties/123456789:runReport", url)
        self.assertNotIn("property", payload)


if __name__ == "__main__":
    unittest.main()
