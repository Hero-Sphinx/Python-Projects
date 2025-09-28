# test_data_manager.py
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
        self.manager.sort_records_by("transect_number")
        self.assertEqual([r.transect_number for r in self.manager.records], [1, 2, 3])

    def test_sort_by_total_bird_count(self):
        self.manager.sort_records_by("total_bird_count")
        self.assertEqual([r.total_bird_count for r in self.manager.records], [50, 150, 200])

    def test_sort_by_species_code(self):
        self.manager.sort_records_by("species_code")
        self.assertEqual([r.species_code for r in self.manager.records], ["SPEC1", "SPEC2", "SPEC3"])

if __name__ == "__main__":
    unittest.main()
