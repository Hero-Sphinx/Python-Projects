# CST8002 - Practical Project 2 - record.py
# Course: CST8002 Programming Language Research Project
# Professor: Stanley Pieda
# Due Date: 12 Oct 2025
# Author: Abdullahi Salami
# Lab Section: CST8002_030
"""
Record (entity/data-transfer) class for the seabird populations dataset.

Enhancements for Project 2:
- Added CSV serialization and deserialization methods.
- Fully documented with programmer comments and docstrings.
- Ready for persistence layer File IO.
"""

from dataclasses import dataclass
from typing import List

@dataclass
class Record:
    """
    Represents one row from the seabird dataset.

    Attributes:
        transect_number (int): Unique identifier for the transect.
        transect_name (str): Name of the transect.
        year (int): Year of the survey.
        species_code (str): Code representing the seabird species.
        total_bird_count (int): Total birds counted during the survey.
        total_transect_distance_surveyed_km (float): Total distance surveyed in kilometers.
    """

    transect_number: int
    transect_name: str
    year: int
    species_code: str
    total_bird_count: int
    total_transect_distance_surveyed_km: float

    def __str__(self) -> str:
        """
        Return a human-readable string representation of the record.
        Demonstrates use of methods and OOP principles.
        """
        return (f"Record(transect_number={self.transect_number}, "
                f"transect_name='{self.transect_name}', "
                f"year={self.year}, species_code='{self.species_code}', "
                f"total_bird_count={self.total_bird_count}, "
                f"distance_km={self.total_transect_distance_surveyed_km})")

    def to_csv(self) -> str:
        """
        Serialize the record as a CSV-formatted string.
        Useful for saving records to a file in persistence layer.

        Returns:
            str: Comma-separated values representing the record.
        """
        return (f"{self.transect_number},{self.transect_name},{self.year},"
                f"{self.species_code},{self.total_bird_count},"
                f"{self.total_transect_distance_surveyed_km}")

    @classmethod
    def from_csv(cls, csv_row: List[str]):
        """
        Create a Record instance from a CSV row (list of strings).
        Useful for reading records from a CSV file.

        Args:
            csv_row (List[str]): List of values representing a single row from CSV.

        Returns:
            Record: Instance of Record populated with CSV data.
        """
        # Convert strings to appropriate types based on dataset
        return cls(
            transect_number=int(csv_row[0]),
            transect_name=csv_row[1],
            year=int(csv_row[2]),
            species_code=csv_row[3],
            total_bird_count=int(csv_row[4]),
            total_transect_distance_surveyed_km=float(csv_row[5])
        )
