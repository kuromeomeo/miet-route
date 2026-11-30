from contextlib import redirect_stdout
from io import StringIO

from main import best_ride, electron_option, format_time, one_bus_option
from main import show_option, time_to_seconds, weekdays


def test_row(group, route, departure, arrival, active_day):
    row = {
        "group": group,
        "route": route,
        "departure_time": departure,
        "arrival_time": arrival,
    }
    for day in weekdays:
        row[day] = "1" if day == active_day else "0"
    return row


# Будний день: пассажир успевает на автобус в момент отправления.
monday_bus = test_row("direct", "19", "08:05", "08:18", "monday")
ready_at = time_to_seconds("08:05")
ride = best_ride([monday_bus], "direct", 0, ready_at)
assert ride["departure"] == ready_at
print("ОК: посадка точно в момент отправления")


# Суббота, воскресенье и праздничный день.
saturday_bus = test_row("direct", "19", "08:10", "08:20", "saturday")
sunday_bus = test_row("direct", "19", "08:30", "08:40", "sunday")
weekend = [saturday_bus, sunday_bus]
ready_at = time_to_seconds("08:00")

assert best_ride(weekend, "direct", 5, ready_at)["departure"] == time_to_seconds("08:10")
assert best_ride(weekend, "direct", 6, ready_at)["departure"] == time_to_seconds("08:30")
assert best_ride(weekend, "direct", 0, ready_at, holiday=True)["departure"] == time_to_seconds("08:30")
print("ОК: суббота, воскресенье и праздничный день")


# Пересадка: первый автобус на остановке отправления не всегда лучший.
first_a = test_row("electron_first_bus", "1", "08:03", "08:11", "monday")
first_b = test_row("electron_first_bus", "10", "08:05", "08:10", "monday")
second_early = test_row("electron_second_bus", "29", "08:12", "08:20", "monday")
second_late = test_row("electron_second_bus", "8", "08:17", "08:25", "monday")
start_at = time_to_seconds("08:00")

missed = electron_option([first_a, second_early, second_late], 0, start_at)
assert missed["rides"][1]["departure"] == time_to_seconds("08:17")

better = electron_option([first_a, first_b, second_early, second_late], 0, start_at)
assert better["rides"][0]["route"] == "10"
assert better["rides"][1]["departure"] == time_to_seconds("08:12")
assert better["campus_at"] == time_to_seconds("08:21")
print("ОК: пропущенная пересадка и выбор более быстрой пары автобусов")


# Рейс понедельника после полуночи можно поймать во вторник.
night_bus = test_row("direct", "19", "24:20", "24:35", "monday")
ride = best_ride([night_bus], "direct", 1, time_to_seconds("00:10"))
assert format_time(ride["departure"]) == "00:20"
assert format_time(ride["arrival"]) == "00:35"
print("ОК: рейс после полуночи")


# Два варианта с одинаковым временем прибытия.
dom_bus = test_row("dom_byta_bus", "8", "08:13", "08:18", "monday")
options = [
    one_bus_option("Автобус 19", [monday_bus], "direct", 0, start_at, 3),
    one_bus_option("Через «Дом быта»", [dom_bus], "dom_byta_bus", 0, start_at, 11),
]
fastest_at = min(option["campus_at"] for option in options)

buffer = StringIO()
with redirect_stdout(buffer):
    for option in options:
        show_option(option, fastest_at, 4, start_at)

assert options[0]["campus_at"] == options[1]["campus_at"]
assert buffer.getvalue().count("самый быстрый вариант") == 2
print("ОК: оба самых быстрых варианта отмечены")