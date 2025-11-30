# CST8002 - Practical Project 2 - menu.py
# Presentation layer: interactive menu for CRUD operations
# Author: Abdullahi Salami
# Lab Section: CST8002_030

import sys
import os

from persistence.file_io import ChartView
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) 
from business.data_manager import DataManager
from model.record import Record

PROGRAMMER_NAME = "Abdullahi Salami"

CSV_FILE = "pacific_rim_nrp_coastalmarine_seabird_populations_1994-2017_data.csv"

def display_menu():
    print(f"\nProgram by {PROGRAMMER_NAME}")
    print("===== Seabird Records Menu =====")
    print("1. Display Records")
    print("2. Add Record")
    print("3. Update Record")
    print("4. Delete Record")
    print("5. Reload from CSV")
    print("6. Save to CSV")
    print("7. Sort Records")
    print("8. Show Species Bar Chart")
    print("9. Exit")

def main():
    manager = DataManager()
    manager.load_from_csv(CSV_FILE, max_records=10)  # initially load some records

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            manager.display_records()
        elif choice == '2':
            try:
                tn = int(input("Transect Number: "))
                name = input("Transect Name: ")
                year = int(input("Year: "))
                code = input("Species Code: ")
                count = int(input("Total Bird Count: "))
                distance = float(input("Distance Surveyed (km): "))
                record = Record(
                    transect_number=tn,
                    transect_name=name,
                    year=year,
                    species_code=code,
                    total_bird_count=count,
                    total_transect_distance_surveyed_km=distance
                )
                manager.add_record(record)
            except ValueError:
                print(f"Program by {PROGRAMMER_NAME}: Invalid input. Try again.")
        elif choice == '3':
            try:
                index = int(input("Index of record to update: "))
                tn = int(input("Transect Number: "))
                name = input("Transect Name: ")
                year = int(input("Year: "))
                code = input("Species Code: ")
                count = int(input("Total Bird Count: "))
                distance = float(input("Distance Surveyed (km): "))
                updated_record = Record(
                    transect_number=tn,
                    transect_name=name,
                    year=year,
                    species_code=code,
                    total_bird_count=count,
                    total_transect_distance_surveyed_km=distance
                )
                manager.edit_record(index, updated_record)
            except ValueError:
                print(f"Program by {PROGRAMMER_NAME}: Invalid input. Try again.")
        elif choice == '4':
            try:
                index = int(input("Index of record to delete: "))
                manager.delete_record(index)
            except ValueError:
                print(f"Program by {PROGRAMMER_NAME}: Invalid input. Try again.")
        elif choice == '5':
            manager.load_from_csv(CSV_FILE, max_records=10)
        elif choice == '6':
            manager.save_to_csv()
        elif choice == '7':
            print("Available fields to sort by: transect_number, transect_name, year, species_code, total_bird_count, total_transect_distance_surveyed_km")
            attr = input("Enter field name to sort by: ").strip()
            manager.sort_records(attr)
            manager.display_records()   
        elif choice == '8':
            ChartView.plot_species_counts(manager.records)
        elif choice == '9':
            print(f"Program by {PROGRAMMER_NAME}: Exiting program.")
            break
        else:
            print(f"Program by {PROGRAMMER_NAME}: Invalid choice. Please enter 1-9.") 
if __name__ == "__main__":
    main()
