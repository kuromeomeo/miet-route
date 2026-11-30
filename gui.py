import tkinter as tk
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
from io import StringIO
from tkinter.scrolledtext import ScrolledText

from main import print_results, time_to_seconds
from tkinter import messagebox

moscow_time = timezone(timedelta(hours=3), name="MSK")

window = tk.Tk()
window.title("Как быстрее добраться до МИЭТа?")
window.geometry("760x600")

clock_label = tk.Label(window, text="Нажмите «Старт» для расчёта.")
clock_label.pack(pady=8)

controls = tk.Frame(window)
controls.pack(pady=4)

manual_mode = tk.BooleanVar(value=False)
holiday_mode = tk.BooleanVar(value=False)

tk.Checkbutton(
    controls, text="Ввести время вручную", variable=manual_mode
).grid(row=0, column=0, columnspan=4, sticky="w")

tk.Label(controls, text="День (1–7)").grid(row=1, column=0, padx=4)
day_entry = tk.Entry(controls, width=4)
day_entry.insert(0, "1")
day_entry.grid(row=1, column=1, padx=4)

tk.Label(controls, text="Время (ЧЧ:ММ)").grid(row=1, column=2, padx=4)
time_entry = tk.Entry(controls, width=7)
time_entry.insert(0, "08:00")
time_entry.grid(row=1, column=3, padx=4)

tk.Checkbutton(
    controls, text="Праздничный день (расписание воскресенья)", variable=holiday_mode
).grid(row=2, column=0, columnspan=4, sticky="w")

output = ScrolledText(window, wrap="word", state="disabled")


def on_start():
    if manual_mode.get():
        try:
            day_number = int(day_entry.get())
            if not 1 <= day_number <= 7:
                raise ValueError

            entered_time = datetime.strptime(time_entry.get().strip(), "%H:%M")
        except ValueError:
            messagebox.showerror(
                "Ошибка ввода", "Введите день от 1 до 7 и время в формате ЧЧ:ММ."
            )
            return

        start_day = day_number - 1
        start_at = time_to_seconds(entered_time.strftime("%H:%M"))
        caption = f"Ручной ввод: день {day_number}, {entered_time:%H:%M} (МСК)"
    else:
        now = datetime.now(moscow_time)
        start_day = now.weekday()
        start_at = time_to_seconds(now.strftime("%H:%M:%S"))
        caption = now.strftime("Время выхода: %d.%m.%Y %H:%M:%S (МСК)")

    holiday = holiday_mode.get()
    if holiday:
        caption += " | Праздничный день"

    buffer = StringIO()
    with redirect_stdout(buffer):
        print_results(start_day, start_at, holiday)

    clock_label.config(text=caption)
    output.config(state="normal")
    output.delete("1.0", tk.END)
    output.insert(tk.END, buffer.getvalue().lstrip("\n"))
    output.config(state="disabled")


start_button = tk.Button(window, text="Старт", command=on_start)
start_button.pack(pady=4)
output.pack(fill="both", expand=True, padx=12, pady=8)

window.mainloop()