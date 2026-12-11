import json
from http.server import HTTPServer
from threading import Thread
import unittest
from urllib.request import urlopen

from prometheus_client.parser import text_string_to_metric_families

from src.server import Handler


class MetricsTests(unittest.TestCase):
    def setUp(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        self.addCleanup(server.server_close)
        self.url = f"http://127.0.0.1:{server.server_port}"
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(server.shutdown)

    def scrape(self):
        with urlopen(self.url + "/metrics", timeout=3) as response:
            self.assertEqual(response.headers.get_content_type(), "text/plain")
            families = text_string_to_metric_families(response.read().decode())
            return {sample.name: sample.value for family in families for sample in family.samples}

    def test_only_business_requests_are_measured(self):
        before = self.scrape()
        with urlopen(self.url + "/health", timeout=3) as response:
            self.assertEqual(json.load(response), {"status": "ok"})
        self.assertEqual(self.scrape(), before)
        with urlopen(self.url + "/", timeout=3) as response:
            self.assertEqual(json.load(response)["app"], "echo-api")
        after = self.scrape()
        for metric in ("echo_api_http_requests_total", "echo_api_http_request_duration_seconds_count"):
            self.assertEqual(after[metric] - before[metric], 1)
