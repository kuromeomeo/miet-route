import csv
from pathlib import Path

project_dir = Path(__file__).resolve().parent
schedule_file = project_dir / "data" / "schedule.csv"

weekdays = [
    "monday", "tuesday", "wednesday", "thursday",
    "friday", "saturday", "sunday",
]


def time_to_seconds(time_text):
    parts = time_text.split(":")
    hours = int(parts[0])
    minutes = int(parts[1])
    seconds = int(parts[2]) if len(parts) == 3 else 0
    return hours * 3600 + minutes * 60 + seconds

SECONDS_PER_DAY = 24 * 3600


def find_rides(schedule, group_name, start_day, ready_at, holiday=False):
    rides = []

    for row in schedule:
        if row["group"] != group_name:
            continue

        departure = time_to_seconds(row["departure_time"])
        arrival = time_to_seconds(row["arrival_time"])

        first_day = ready_at // SECONDS_PER_DAY - departure // SECONDS_PER_DAY

        for day_offset in range(first_day, first_day + 15):
            weekday = weekdays[(start_day + day_offset) % 7]
            if holiday and day_offset == 0:
                weekday = "sunday"

            departure_at = day_offset * SECONDS_PER_DAY + departure

            if row[weekday] == "1" and departure_at >= ready_at:
                rides.append({
                    "route": row["route"],
                    "ready": ready_at,
                    "departure": departure_at,
                    "arrival": day_offset * SECONDS_PER_DAY + arrival,
                })
                break

    return rides


def best_ride(schedule, group_name, start_day, ready_at, holiday=False):
    rides = find_rides(schedule, group_name, start_day, ready_at, holiday)
    return min(rides, key=lambda ride: ride["arrival"], default=None)


def one_bus_option(title, schedule, group_name, start_day, start_at,
                   walk_minutes, holiday=False):
    ready_at = start_at + walk_minutes * 60
    ride = best_ride(schedule, group_name, start_day, ready_at, holiday)

    result = {
        "title": title,
        "rides": [],
        "campus_at": None,
        "walk_minutes": walk_minutes + 1,
    }

    if ride is not None:
        result["rides"] = [ride]
        result["campus_at"] = ride["arrival"] + 60

    return result


def electron_option(schedule, start_day, start_at, holiday=False):

    result = {
        "title": "Через «Электрон»",
        "rides": [],
        "campus_at": None,
        "walk_minutes": 3 + 2 + 1,
    }
    ready_at = start_at + 3 * 60

    for first_bus in find_rides(
        schedule, "electron_first_bus", start_day, ready_at, holiday
    ):
        second_ready_at = first_bus["arrival"] + 2 * 60
        second_bus = best_ride(
            schedule, "electron_second_bus", start_day, second_ready_at, holiday
        )

        if second_bus is None:
            continue

        campus_at = second_bus["arrival"] + 60
        if result["campus_at"] is None or campus_at < result["campus_at"]:
            result["rides"] = [first_bus, second_bus]
            result["campus_at"] = campus_at

    return result


def format_duration(total_seconds):
    minutes, seconds = divmod(total_seconds, 60)
    if seconds:
        return f"{minutes} мин {seconds} с"
    return f"{minutes} мин"


def show_option(option, fastest_at, least_walk, start_at):
    print(f"\n{option['title']}")

    if option["campus_at"] is None:
        print("Нет подходящего рейса")
        return

    total_wait = 0

    for number, ride in enumerate(option["rides"], start=1):
        if number == 2:
            print(f"На противоположной остановке: {format_time(ride['ready'])}")
        else:
            print(f"На остановке: {format_time(ride['ready'])}")

        wait = ride["departure"] - ride["ready"]
        total_wait += wait

        print(f"Маршрут: {ride['route']}")
        print(f"Посадка: {format_time(ride['departure'])}")
        print(f"Высадка: {format_time(ride['arrival'])}")
        print(f"Ожидание автобуса: {format_duration(wait)}")

    total_time = option["campus_at"] - start_at
    print(f"В МИЭТе: {format_time(option['campus_at'])}")
    print(f"Всего в пути: {format_duration(total_time)}")
    print(f"Пешком с учётом перехода: {option['walk_minutes']} мин")
    print(f"Всего ожидание: {format_duration(total_wait)}")

    if option["campus_at"] == fastest_at:
        print("самый быстрый вариант")
    if option["walk_minutes"] == least_walk:
        print("меньше всего пешком")

def format_time(total_seconds):
    days, seconds_today = divmod(total_seconds, 24 * 3600)
    hours, remaining = divmod(seconds_today, 3600)
    minutes, seconds = divmod(remaining, 60)

    clock = f"{hours:02d}:{minutes:02d}"
    if seconds:
        clock += f":{seconds:02d}"
    if days:
        clock += f" (+{days} дн.)"
    return clock



def map_links():
    stops_file = project_dir / "data" / "stops.csv"
    stops_by_id = {}

    with stops_file.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            stops_by_id[row["stop_id"]] = row

    map_stops = [
        ("13777", "Студенческая — посадка"),
        ("13816", "Электрон — высадка"),
        ("13817", "Электрон — посадка после перехода"),
        ("13768", "Дом быта — посадка"),
        ("13739", "МИЭТ — высадка"),
    ]

    links = []
    for stop_id, label in map_stops:
        stop = stops_by_id[stop_id]
        point = f"{stop['stop_lon']},{stop['stop_lat']}"
        url = f"https://yandex.ru/maps/?pt={point}&z=18&l=map"
        links.append((label, url))

    return links




def main():
    try:
        day_number = int(input("День недели (1 — понедельник, 7 — воскресенье): "))
        start_text = input("Время выхода (ЧЧ:ММ): ").strip()
        hours, minutes = start_text.split(":")

        if not (1 <= day_number <= 7 and 0 <= int(hours) <= 23 and 0 <= int(minutes) <= 59):
            raise ValueError
    except ValueError:
        print("Введите день от 1 до 7 и время от 00:00 до 23:59.")
        return

    start_day = day_number - 1
    start_at = time_to_seconds(start_text)
    print_results(start_day, start_at)


def print_results(start_day, start_at, holiday=False, show_map_links=True):
    with schedule_file.open(encoding="utf-8-sig", newline="") as source:
        schedule = list(csv.DictReader(source))

        options = [
        one_bus_option(
            "Прямой автобус 19", schedule, "direct", start_day, start_at, 3, holiday
        ),
        electron_option(schedule, start_day, start_at, holiday),
        one_bus_option(
            "Через «Дом быта»", schedule, "dom_byta_bus", start_day, start_at, 11, holiday
        ),
    ]

    fastest_at = min(
        (option["campus_at"] for option in options if option["campus_at"] is not None),
        default=None,
    )

    options.sort(key=lambda option: (
        option["campus_at"] is None,
        option["campus_at"],
    ))

    least_walk = min(
        (option["walk_minutes"] for option in options if option["campus_at"] is not None),
        default=None,
    )

    for option in options:
        show_option(option, fastest_at, least_walk, start_at)

    if show_map_links:
        print("\nОстановки на Яндекс Картах")
        for label, url in map_links():
            print(f"{label}: {url}")

if __name__ == "__main__":
    main()

