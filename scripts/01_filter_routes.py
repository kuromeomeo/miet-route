import csv
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent
input_file = project_dir / "raw" / "routes.txt"
output_file = project_dir / "data" / "routes.csv"

wanted_names = [
    "З-1", "З-10", "З-12", "З-19", "З-27", "е41",
    "З-3", "З-8", "З-11", "З-29", "З-32", "З-32к",
]

output_columns = ["route_id", "route_short_name"]
selected_routes = []

with input_file.open(encoding="utf-8-sig", newline="") as source:
    reader = csv.DictReader(source)

    for row in reader:
        route_name = row["route_short_name"]

        if route_name in wanted_names:
            selected_routes.append({
                "route_id": row["route_id"],
                "route_short_name": route_name,

            })

            with output_file.open("w", encoding="utf-8", newline="") as destination:
                writer = csv.DictWriter(destination, fieldnames=output_columns)
                writer.writeheader()
                writer.writerows(selected_routes)

    print(f"Найдено маршрутов: {len(selected_routes)}")