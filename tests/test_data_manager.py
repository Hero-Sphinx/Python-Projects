# CST8002 - Practical Project 2 - test_data_manager.py
# Course: CST8002 Programming Language Research Project
# Professor: Stanley Pieda
# Due Date: Oct 12, 2025
# Author: Abdullahi Salami
# Lab Section: CST8002_030

import unittest
from model.record import Record
from business.data_manager import DataManager

class TestDataManager(unittest.TestCase):

    def setUp(self):
        self.manager = DataManager()
        self.record = Record(1, "T1", 2020, "SP1", 10, 12.5)
        self.manager.add_record(self.record)

    def test_add_record(self):
        self.assertEqual(len(self.manager.records), 1)

    def test_edit_record(self):
        updated = Record(1, "UPDATED", 2021, "SP2", 20, 25.0)
        self.manager.edit_record(0, updated)
        self.assertEqual(self.manager.records[0].transect_name, "UPDATED")

    def test_delete_record(self):
        self.manager.delete_record(0)
        self.assertEqual(len(self.manager.records), 0)

if __name__ == "__main__":
    unittest.main() 