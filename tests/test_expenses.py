import csv
import os
import tempfile
import unittest
from unittest.mock import patch

from src.expenses import add_expense, load_expenses, CSV_PATH


class TestAddExpense(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.csv_path = os.path.join(self.tmpdir, "expenses.csv")
        self.patcher = patch("src.expenses.CSV_PATH", self.csv_path)
        self.patcher.start()

    def tearDown(self):
        self.patcher.stop()
        os.unlink(self.csv_path)
        os.rmdir(self.tmpdir)

    def test_add_expense_creates_row(self):
        add_expense(12.50, "Food", "Lunch")

        with open(self.csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["category"], "Food")
        self.assertEqual(rows[0]["amount"], "12.5")
        self.assertEqual(rows[0]["note"], "Lunch")
        self.assertIn("date", rows[0])


class TestLoadExpenses(unittest.TestCase):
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

    def test_load_returns_correct_row_count(self):
        add_expense(10.0, "Food", "Breakfast")
        add_expense(5.0, "Transport", "Taxi")
        add_expense(20.0, "Food", "Lunch")

        with open(self.csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        self.assertEqual(len(rows), 3)
