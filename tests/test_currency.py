import os
import tempfile
import unittest
from unittest.mock import patch

from src.currency import get_usd_rate


class TestGetUsdRate(unittest.TestCase):
    @patch("src.currency.requests.get")
    @patch("src.currency.os.getenv", return_value="fake_key")
    def test_returns_float_greater_than_zero(self, mock_getenv, mock_get):
        mock_response = mock_get.return_value
        mock_response.json.return_value = {
            "result": "success",
            "conversion_rates": {"USD": 0.74},
        }

        rate = get_usd_rate()

        self.assertIsInstance(rate, float)
        self.assertGreater(rate, 0)
        self.assertAlmostEqual(rate, 0.74)

    @patch("src.currency.requests.get")
    @patch("src.currency.os.getenv", return_value=None)
    def test_raises_error_without_key(self, mock_getenv, mock_get):
        with self.assertRaises(RuntimeError):
            get_usd_rate()
