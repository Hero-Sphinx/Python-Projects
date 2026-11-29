# Seabird Population Records Manager

A layered Python application for exploring and managing real wildlife survey data: **seabird population counts from Pacific Rim National Park Reserve (1994–2017)**, from Canada's open government data.

Built for CST8002 (Programming Language Research Project) at Algonquin College, developed across four iterations (branches `Project1` → `project4`).

## Features

- **Load** records from the original open-data CSV, with error handling for malformed rows
- **Create, read, update and delete** records from an interactive menu
- **Sort** by transect number, species code or total bird count
- **Save** the current records to a new CSV file
- **Visualize** total bird counts per species as a bar chart (matplotlib)

## Architecture

The code is split into layers, so each part has one job:

| Layer | Folder | Responsibility |
|---|---|---|
| Model | `model/` | The `Record` class for one survey entry |
| Business | `business/` | `DataManager`: add, edit, delete and sort records |
| Persistence | `persistence/` | `FileIO`: read and write CSV files |
| Presentation | `presentation/` | The interactive menu |
| Visualization | `visualization/` | Bar chart of species counts |

## Getting started

Requires Python 3.10+ and matplotlib.

```bash
pip install matplotlib
python -m presentation.menu
```

## Tests

8 unit tests (Python `unittest`) cover record creation, adding, editing and deleting records, CSV read and write, and all three sort orders.

```bash
python -m unittest discover -s tests -p "test_*.py"
```

## Dataset

`pacific_rim_nrp_coastalmarine_seabird_populations_1994-2017_data.csv`, open government data (Pacific Rim National Park Reserve, coastal marine seabird population surveys, 1994–2017).

## Author

[Hero-Sphinx](https://github.com/Hero-Sphinx)
