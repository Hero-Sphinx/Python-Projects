# CST8002 - Practical Project 2 - file_io.py
# Persistence layer: handles reading and writing CSV files
# Author: Abdullahi Salami
# Lab Section: CST8002_030

import csv
import uuid
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model.record import Record
from typing import List

PROGRAMMER_NAME = "Abdullahi Salami"

class FileIO:
    """
    Handles reading from and writing to CSV files for Record objects.
    Always prints the programmer's name during operations.
    """

    @staticmethod
    def read_csv(file_path: str, max_records: int = 100) -> List[Record]:
        """
        Reads CSV file and returns a list of Record objects.

        Args:
            file_path (str): Path to the input CSV file.
            max_records (int): Maximum number of records to read.

        Returns:
            List[Record]: List of Record objects.
        """
        print(f"Program by {PROGRAMMER_NAME}: Reading CSV file '{file_path}'")
        records = []
        try:
            with open(file_path, newline='', encoding='latin-1') as csvfile:
                reader = csv.reader(csvfile)
                headers = next(reader, None)  # Skip header row safely
                for i, row in enumerate(reader):
                    if i >= max_records:
                        break
                    try:
                        records.append(Record.from_csv(row))
                    except ValueError:
                        # Skip rows that cannot be converted (e.g., header row or malformed)
                        continue
        except FileNotFoundError:
            print(f"Program by {PROGRAMMER_NAME}: Error - File '{file_path}' not found.")
        except Exception as e:
            print(f"Program by {PROGRAMMER_NAME}: An error occurred while reading the file: {e}")
        return records

    @staticmethod
    def write_csv(records: List[Record], output_folder: str = ".") -> str:
        """
        Writes a list of Record objects to a new CSV file with a UUID filename.

        Args:
            records (List[Record]): List of Record objects to save.
            output_folder (str): Folder to save the output CSV.

        Returns:
            str: Path to the created CSV file.
        """
        filename = f"{output_folder}/records_{uuid.uuid4().hex}.csv"
        print(f"Program by {PROGRAMMER_NAME}: Saving CSV file '{filename}'")
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                # Write header row
                writer.writerow([
                    "transect_number", "transect_name", "year",
                    "species_code", "total_bird_count",
                    "total_transect_distance_surveyed_km"
                ])
                for record in records:
                    writer.writerow(record.to_csv().split(','))
            print(f"Program by {PROGRAMMER_NAME}: Records saved successfully")
        except Exception as e:
            print(f"Program by {PROGRAMMER_NAME}: An error occurred while writing the file: {e}")
        return filename

# Test block
if __name__ == "__main__":
    # Read first 5 records from the actual dataset
    test_records = FileIO.read_csv(
        "pacific_rim_nrp_coastalmarine_seabird_populations_1994-2017_data.csv",
        max_records=5
    )

    # Print each record with programmer name
    for r in test_records:
        print(f"Program by {PROGRAMMER_NAME}: {r}")

    # Save to a new CSV
    FileIO.write_csv(test_records)
