# CST8002 - Practical Project 4 - chart_view.py
# Author: Abdullahi Salami
# Lab Section: CST8002_030

import matplotlib.pyplot as plt

class ChartView:

    @staticmethod
    def plot_species_counts(records):
        # create dataset grouped by species
        species_counts = {}
        for r in records:
            species_counts[r.species_code] = species_counts.get(r.species_code, 0) + r.total_bird_count

        # extract X,Y values
        species = list(species_counts.keys())
        counts = list(species_counts.values())

        # Plot
        plt.bar(species, counts)
        plt.title("Total Bird Count per Species")
        plt.xlabel("Species Code")
        plt.ylabel("Total Bird Count")
        plt.show()