from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
from io import StringIO
from pathlib import Path

import webview

from main import print_results, time_to_seconds


class RouteApi:
    def calculate(self, manual, day_text, clock_text, holiday):
        if manual:
            try:
                day_number = int(day_text)
                if not 1 <= day_number <= 7:
                    raise ValueError
                entered_time = datetime.strptime(clock_text, "%H:%M")
            except ValueError:
                return {
                    "caption": "Введите день от 1 до 7 и время в формате ЧЧ:ММ.",
                    "result": "",
                }

            start_day = day_number - 1
            start_at = time_to_seconds(entered_time.strftime("%H:%M"))
            caption = f"Ручной ввод: день {day_number}, {entered_time:%H:%M} (МСК)"
        else:
            moscow = timezone(timedelta(hours=3))
            now = datetime.now(moscow)
            start_day = now.weekday()
            start_at = time_to_seconds(now.strftime("%H:%M:%S"))
            caption = now.strftime("Время выхода: %d.%m.%Y %H:%M:%S (МСК)")

        if holiday:
            caption += " | Праздничный день"

        buffer = StringIO()
        with redirect_stdout(buffer):
            print_results(start_day, start_at, holiday, show_map_links=False)

        return {"caption": caption, "result": buffer.getvalue().strip()}


if __name__ == "__main__":
    page = Path(__file__).resolve().parent / "assets" / "route-app.html"
    webview.create_window(
        "Как быстрее добраться до МИЭТа?",
        html=page.read_text(encoding="utf-8"),
        js_api=RouteApi(),
        width=1100,
        height=700,
    )
    webview.start(gui="edgechromium")