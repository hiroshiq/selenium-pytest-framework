import csv
from pathlib import Path

def get_csv_data(relative_path):
    base_path = Path(__file__).resolve().parent.parent
    file_path = base_path / relative_path

    data = []
    with open(file_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data
