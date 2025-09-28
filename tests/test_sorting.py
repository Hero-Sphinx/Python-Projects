# test_data_manager.py
import sys
import os

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import unittest
from business.data_manager import DataManager
from model.record import Record

class TestDataManagerSorting(unittest.TestCase):
    def setUp(self):
        # Initialize DataManager with sample records
        self.manager = DataManager()
        self.manager.records = [
            Record(2, "Transect B", 2020, "SPEC2", 50, 100.0),
            Record(1, "Transect A", 2019, "SPEC1", 200, 150.0),
            Record(3, "Transect C", 2021, "SPEC3", 150, 120.0),
        ]

    def test_sort_by_transect_number(self):
        self.manager.sort_records("transect_number")
        self.assertEqual([r.transect_number for r in self.manager.records], [1, 2, 3])

    def test_sort_by_total_bird_count(self):
        self.manager.sort_records("total_bird_count")
        self.assertEqual([r.total_bird_count for r in self.manager.records], [50, 150, 200])

    def test_sort_by_species_code(self):
        self.manager.sort_records("species_code")
        self.assertEqual([r.species_code for r in self.manager.records], ["SPEC1", "SPEC2", "SPEC3"])

if __name__ == "__main__":
    unittest.main()
