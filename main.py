# CST8002 - Practical Project 1 - main.py
# Course: CST8002 Programming Language Research Project
# Professor: Stanley Pieda
# Due Date: Sept 21, 2025
# Author: Abdullahi Salami
# Lab Section: CST8002_030
"""
Main program for Practical Project 1.
- Reads seabird population dataset
- Initializes Record objects
- Loops through records and prints them
- Demonstrates variables, methods, loops, File-IO, exception handling, and lists
"""

import csv
from pathlib import Path
from record import Record  # Importing my Record class

# --- File-IO and Exception Handling ---
dataset_file = Path("pacific_rim_nrp_coastalmarine_seabird_populations_1994-2017_data.csv")
records = [] # array

try:
    with dataset_file.open(newline='', encoding='utf-8', errors='ignore') as csvfile:
        reader = csv.DictReader(csvfile)  # Use DictReader to map column names to values
        for row in reader:
            # --- Creating Record objects from CSV data ---
            try:
                record = Record(
                    transect_number=int(row['Transect Number']),
                    transect_name=row['Transect Name'],
                    year=int(row['Year']),
                    species_code=row['Species code'],
                    total_bird_count=int(row['Total bird count']),
                    total_transect_distance_surveyed_km=float(row['Total transect distance surveyed (km)'])
                )
                records.append(record)  # --- Storing records in a list ---
            except ValueError as ve:
                print(f"Skipping row due to conversion error: {ve}")
except FileNotFoundError:
    print(f"Error: Dataset file not found at {dataset_file}")
    exit(1)

# --- Looping through the data structure and outputting records ---

for rec in records[:10]:  # Displaying only first 10 records as a sample
    print(rec)

print("Full Name: Abdullahi Salami\n")  # Full name always visible as requested 