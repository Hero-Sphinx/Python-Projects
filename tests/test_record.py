# CST8002 - Practical Project 2 - test_record.py
# Course: CST8002 Programming Language Research Project
# Professor: Stanley Pieda
# Due Date: Oct 12, 2025
# Author: Abdullahi Salami
# Lab Section: CST8002_030

import unittest
from model.record import Record

class TestRecord(unittest.TestCase):

    def test_record_creation(self):
        record = Record(
            transect_number=1,
            transect_name="Test Transect",
            year=2025,
            species_code="TEST",
            total_bird_count=100,
            total_transect_distance_surveyed_km=50.5
        )
        self.assertEqual(record.transect_number, 1)
        self.assertEqual(record.transect_name, "Test Transect")
        self.assertEqual(record.year, 2025)
        self.assertEqual(record.species_code, "TEST")
        self.assertEqual(record.total_bird_count, 100)
        self.assertAlmostEqual(record.total_transect_distance_surveyed_km, 50.5)

if __name__ == "__main__":
    unittest.main()
