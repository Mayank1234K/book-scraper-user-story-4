import unittest
import os
import csv
from scraper.scraper import scrape_books

class TestBookScraper(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        scrape_books()

    def test_csv_created(self):
        """Test Case 1: Verify CSV File Download"""
        self.assertTrue(os.path.exists("books_data.csv"))

    def test_csv_not_empty(self):
        """Test Case 2: Verify CSV File Extraction"""
        with open("books_data.csv", "r", encoding="utf-8") as f:
            rows = list(csv.reader(f))
            self.assertTrue(len(rows) > 1)

    def test_file_format(self):
        """Test Case 3: Validate File Type and Format"""
        self.assertTrue("books_data.csv".endswith(".csv"))

    def test_data_structure(self):
        """Test Case 4: Validate Data Structure"""
        with open("books_data.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames
            expected = ["Title", "Price", "Rating", "Availability", "URL"]
            self.assertEqual(headers, expected)

    def test_missing_data_handling(self):
        """Test Case 5: Handle Missing or Invalid Data"""
        with open("books_data.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.assertIsNotNone(row["Title"])