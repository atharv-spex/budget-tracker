import csv
import os
import tempfile
import unittest
from unittest.mock import patch

from unittest.mock import call

from src.expenses import add_expense
from src.reports import monthly_summary


class TestMonthlySummary(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.csv_path = os.path.join(self.tmpdir, "expenses.csv")
        self.patcher = patch("src.expenses.CSV_PATH", self.csv_path)
        self.patcher.start()

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.csv_path):
            os.unlink(self.csv_path)
        os.rmdir(self.tmpdir)

    def test_totals_add_up_correctly(self):
        add_expense(10.0, "Food", "Breakfast")
        add_expense(5.0, "Transport", "Taxi")
        add_expense(20.0, "Food", "Lunch")
        add_expense(3.0, "Transport", "Bus")

        with patch("src.reports.print") as mock_print:
            with patch("src.reports.get_usd_rate", return_value=0.74):
                monthly_summary()

        mock_print.assert_has_calls([
            call("Food: $30.00"),
            call("Transport: $8.00"),
            call("Grand Total: $38.00"),
        ])
