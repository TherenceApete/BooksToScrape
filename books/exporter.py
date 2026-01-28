import csv
from pathlib import Path


def write_to_csv(data, category=None):
    this_file = Path(__file__).resolve()
    project_root = this_file.parent.parent
    generated_files_path = project_root / "generated_files"
    generated_files_path.mkdir(parents=True, exist_ok=True)


    filename = "books.csv"
    if category:
        filename = f"{category}_books.csv"
    csv_path = generated_files_path / filename
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        fieldnames = ["Title", "Price", "Availability", "Rating", "URL"]
        csv_writer = csv.DictWriter(f, fieldnames=fieldnames)
        csv_writer.writeheader()

        for book in data:
            row_dict = dict(zip(fieldnames, book))
            csv_writer.writerow(row_dict)
    print(f"Total books scrapped: {len(data)}")
