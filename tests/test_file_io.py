# CST8002 - Practical Project 2 - test_file_io.py
# Course: CST8002 Programming Language Research Project
# Professor: Stanley Pieda
# Due Date: Oct 12, 2025
# Author: Abdullahi Salami
# Lab Section: CST8002_030

import unittest
import os
from model.record import Record
from persistence.file_io import FileIO

class TestFileIO(unittest.TestCase):

    def test_write_and_read_csv(self):
        # Create dummy records
        records = [
            Record(1, "T1", 2020, "SP1", 10, 12.5),
            Record(2, "T2", 2021, "SP2", 20, 25.0),
        ]

        # Save to CSV
        filename = FileIO.write_csv(records, output_folder=".")
        self.assertTrue(os.path.exists(filename))

        # Read back
        loaded = FileIO.read_csv(filename, max_records=10)
        self.assertEqual(len(loaded), 2)
        self.assertEqual(loaded[0].transect_name, "T1")

        # Cleanup
        os.remove(filename)

if __name__ == "__main__":
    unittest.main()
