import csv
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent
input_file = project_dir / "raw" / "stops.txt"
output_file = project_dir / "data" / "stops.csv"

wanted_stop_ids = [
    "13777", "13778",
    "13816", "13817",
    "13767", "13768",
    "13738", "13739",
]

output_columns = ["stop_id", "stop_name", "stop_lat", "stop_lon"]
selected_stops = []

with input_file.open(encoding="utf-8-sig", newline="") as source:
    reader = csv.DictReader(source)

    for row in reader:
        stop_id = row["stop_id"]

        if stop_id in wanted_stop_ids:
            selected_stops.append({
                "stop_id": stop_id,
                "stop_name": row["stop_name"],
                "stop_lat": row["stop_lat"],
                "stop_lon": row["stop_lon"]
                

            })

            with output_file.open("w", encoding="utf-8", newline="") as destination:
                writer = csv.DictWriter(destination, fieldnames=output_columns)
                writer.writeheader()
                writer.writerows(selected_stops)

    print(f"Найдено остановок: {len(selected_stops)}")