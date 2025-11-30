# CST8002 - Practical Project 2 - data_manager.py
# Business layer: manages in-memory records and user operations
# Author: Abdullahi Salami
# Lab Section: CST8002_030

from typing import List 
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model.record import Record
from persistence.file_io import FileIO

PROGRAMMER_NAME = "Abdullahi Salami"

class DataManager:
    """
    Handles all operations on records in memory.
    Acts as the business layer between model and persistence.
    """

    def __init__(self):
        self.records: List[Record] = []

    def load_from_csv(self, file_path: str, max_records: int = 100):
        """Load records from CSV into memory, replacing any existing records."""
        self.records = FileIO.read_csv(file_path, max_records)
        print(f"Program by {PROGRAMMER_NAME}: Loaded {len(self.records)} records into memory")

    def save_to_csv(self, output_folder: str = "."):
        """Persist records in memory to a new CSV file."""
        filename = FileIO.write_csv(self.records, output_folder)
        print(f"Program by {PROGRAMMER_NAME}: Saved records to '{filename}'")

    def display_records(self, limit: int = 10):
        """Display up to 'limit' records in memory."""
        print(f"Program by {PROGRAMMER_NAME}: Displaying up to {limit} records")
        for i, record in enumerate(self.records[:limit]):
            print(f"Program by {PROGRAMMER_NAME}: {record}")

    def add_record(self, record: Record):
        """Add a new record to memory."""
        self.records.append(record)
        print(f"Program by {PROGRAMMER_NAME}: Added new record: {record}")

    def delete_record(self, index: int):
        """Delete a record by its index in memory."""
        try:
            removed = self.records.pop(index)
            print(f"Program by {PROGRAMMER_NAME}: Deleted record: {removed}")
        except IndexError:
            print(f"Program by {PROGRAMMER_NAME}: Error - Invalid index {index}")

    def edit_record(self, index: int, updated_record: Record):
        """Update a record by index."""
        try:
            self.records[index] = updated_record
            print(f"Program by {PROGRAMMER_NAME}: Updated record at index {index}")
        except IndexError:
            print(f"Program by {PROGRAMMER_NAME}: Error - Invalid index {index}")

    def sort_records(self, key_name: str):
        """Sort records in memory by a given attribute (column)."""
        try:
            self.records = sorted(self.records, key=lambda r: getattr(r, key_name))
            print(f"Program by {PROGRAMMER_NAME}: Records sorted by '{key_name}'")
        except AttributeError:
            print(f"Program by {PROGRAMMER_NAME}: Error - Invalid attribute '{key_name}'")


    def get_record(self, index: int) -> Record:
        """Return a single record by index."""
        try:
            return self.records[index]
        except IndexError:
            print(f"Program by {PROGRAMMER_NAME}: Error - Invalid index {index}")
            return None

# Test block - full CRUD demo
if __name__ == "__main__":
    manager = DataManager()

    # 1️⃣ Load first 5 records from CSV
    manager.load_from_csv(
        "pacific_rim_nrp_coastalmarine_seabird_populations_1994-2017_data.csv",
        max_records=5
    )

    # 2️⃣ Display loaded records
    manager.display_records()

    # 3️⃣ Add a new record
    new_record = Record(
        transect_number=999,
        transect_name="TEST TRANSECT",
        year=2025,
        species_code="TEST",
        total_bird_count=123,
        total_transect_distance_surveyed_km=50.0
    )
    manager.add_record(new_record)

    # Display again to confirm addition
    manager.display_records()

    # 4️⃣ Edit the first record
    updated_record = Record(
        transect_number=1,
        transect_name="UPDATED TRANSECT",
        year=1999,
        species_code="UPDT",
        total_bird_count=999,
        total_transect_distance_surveyed_km=400.0
    )
    manager.edit_record(0, updated_record)

    # Display again to confirm edit
    manager.display_records()

    # 5️⃣ Delete the second record (index 1)
    manager.delete_record(1)

    # Display again to confirm deletion
    manager.display_records()

    # 6️⃣ Save all records to a new CSV
    manager.save_to_csv() 