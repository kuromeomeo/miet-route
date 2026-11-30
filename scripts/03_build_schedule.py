import csv
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent
raw_dir = project_dir / "raw"
data_dir = project_dir / "data"

weekdays = [
    "monday", "tuesday", "wednesday", "thursday",
    "friday", "saturday", "sunday",
]

groups = {
    "direct": ("13777", "13739", ["19"]),
    "electron_first_bus": ("13777", "13816", ["1", "10", "12", "27", "е41"]),
    "electron_second_bus": ("13817", "13739", ["3", "8", "11", "29", "32", "32к"]),
    "dom_byta_bus": ("13768", "13739", ["3", "8", "11", "19", "29", "32", "32к"]),
}

route_names_by_id = {}
with (data_dir / "routes.csv").open(encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        route_name = row["route_short_name"]
        if route_name.startswith("З-"):
            route_name = route_name[2:]
        route_names_by_id[row["route_id"]] = route_name

trips_by_id = {}
with (raw_dir / "trips.txt").open(encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        if row["route_id"] in route_names_by_id:
            trips_by_id[row["trip_id"]] = row

calendar_by_service = {}
with (raw_dir / "calendar.txt").open(encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        calendar_by_service[row["service_id"]] = row

used_stop_ids = ["13777", "13816", "13817", "13768", "13739"]
stops_by_trip = {}
with (raw_dir / "stop_times.txt").open(encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        trip_id = row["trip_id"]
        if trip_id in trips_by_id and row["stop_id"] in used_stop_ids:
            if trip_id not in stops_by_trip:
                stops_by_trip[trip_id] = []
            stops_by_trip[trip_id].append(row)

schedule_rows = []
for group_name, (from_stop_id, to_stop_id, route_names) in groups.items():
    group_count = 0

    for trip_id, stop_rows in stops_by_trip.items():
        trip = trips_by_id[trip_id]
        route_name = route_names_by_id[trip["route_id"]]
        if route_name not in route_names:
            continue

        for boarding in stop_rows:
            if boarding["stop_id"] != from_stop_id:
                continue

            for arrival in stop_rows:
                if arrival["stop_id"] != to_stop_id:
                    continue
                if int(boarding["stop_sequence"]) >= int(arrival["stop_sequence"]):
                    continue

                service_id = trip["service_id"]
                if service_id not in calendar_by_service:
                    raise SystemExit(f"Расписание service_id={service_id} не найдено")

                schedule_row = {
                    "group": group_name,
                    "route": route_name,
                    "trip_id": trip_id,
                    "service_id": service_id,
                    "from_stop_id": from_stop_id,
                    "to_stop_id": to_stop_id,
                    "departure_time": boarding["departure_time"],
                    "arrival_time": arrival["arrival_time"],
                }
                for day in weekdays:
                    schedule_row[day] = calendar_by_service[service_id][day]

                schedule_rows.append(schedule_row)
                group_count += 1

    print(f"{group_name}: {group_count}")

output_columns = [
    "group", "route", "trip_id", "service_id",
    "from_stop_id", "to_stop_id", "departure_time", "arrival_time",
] + weekdays

with (data_dir / "schedule.csv").open("w", encoding="utf-8", newline="") as destination:
    writer = csv.DictWriter(destination, fieldnames=output_columns)
    writer.writeheader()
    writer.writerows(schedule_rows)

print(f"Всего записей: {len(schedule_rows)}")
print("Файл сохранён: data/schedule.csv")