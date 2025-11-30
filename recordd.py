# CST8002 - Practical Project 1 - record.py
# Course: CST8002 Programming Language Research Project
# Professor: Stanley Pieda
# Due Date: Sep 21, 2025
# Author: Abdullahi Salami
# Lab Section: CST8002_030
"""
Record (entity/data-transfer) class for the seabird populations dataset.
- I demonstrated the use of a class (OOP requirement)
- I used variables for each column in the dataset
- Later down the line, I implemented a __str__ method (method requirement) to show data in a readable way.
- I then stored in a separate source code file (requirement for record object)
"""

from dataclasses import dataclass

@dataclass
class Record:
    """Represents one row from the seabird dataset."""

    transect_number: int
    transect_name: str
    year: int
    species_code: str
    total_bird_count: int
    total_transect_distance_surveyed_km: float

    def __str__(self) -> str:
        
        """
        Returns a readable string representation of the record.
        Demonstrates the use of a method for outputting object data.
        """
        return (f"Record(transect_number={self.transect_number}, "
                f"transect_name='{self.transect_name}', "
                f"year={self.year}, species_code='{self.species_code}', "
                f"total_bird_count={self.total_bird_count}, "
                f"distance_km={self.total_transect_distance_surveyed_km})")
