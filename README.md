# Как быстрее добраться до МИЭТа?

[Tiếng Việt](#vi) · [English](#en) · [Русский](#ru)

## VI

Chương trình Python so sánh ba cách đi từ ký túc xá ở **ул. Юности, 11**
đến trường **МИЭТ, площадь Шокина, 1**, Зеленоград.

| Phương án | Đi bộ và qua đường |
| --- | ---: |
| Xe 19 đi thẳng từ Студенческая | 4 phút |
| Đổi xe ở Электрон | 6 phút |
| Đi bộ tới Дом быта rồi đón xe | 12 phút |

Chương trình hiện cả ba phương án, xếp theo giờ vào trường và đánh dấu tất
cả phương án đồng hạng nhanh nhất. Kết quả có số tuyến, giờ lên xuống xe,
tổng thời gian, thời gian chờ và thời gian đi bộ. Liên kết Yandex Maps
cho phép xem từng trạm, với hai ghim riêng cho điểm xuống và điểm lên ở Электрон.

**Chuẩn bị và chạy.** Dự án được kiểm tra trên Windows với Python 3.13
và dùng Tkinter. Làm theo [các lệnh PowerShell](#powershell) để chuẩn bị GTFS,
tạo CSV và chạy `gui.py`. Giao diện bằng tiếng Nga. Bấm **«Старт»** để tính
theo giờ Moscow tại thời điểm bấm. Để nhập tay, chọn
**«Ввести время вручную»**, rồi nhập thứ từ `1` (thứ Hai) đến `7` (Chủ nhật)
và giờ rời ký túc xá. Bạn cũng có thể chạy `main.py` để nhập tay trong terminal.

**Quy tắc lịch.** Thứ Bảy và Chủ nhật có cờ riêng. Ô **«Праздничный день»**
dùng mẫu Chủ nhật cho ngày khởi hành đã chọn. Chương trình dùng mẫu tuần
từ bản GTFS đã lưu. Giờ đến là dự kiến theo lịch, chưa tính kẹt xe, hủy chuyến
hoặc chậm chuyến thực tế.

**Mốc kiểm tra.** Thứ Hai lúc `08:00`, giờ vào trường dự kiến là `08:18`
qua Дом быта, `08:19` bằng xe 19 và `08:26` qua Электрон.

## EN

This Python app compares three ways to get from the dormitory at
**11 Yunosti Street** to **MIET, 1 Shokina Square**, in Zelenograd.

| Option | Walking and street crossing |
| --- | ---: |
| Direct bus 19 from Studencheskaya | 4 min |
| Transfer at Elektron | 6 min |
| Walk to Dom Byta and take a bus | 12 min |

The app displays all three options, ranks them by arrival time at the
university, and marks every option tied for fastest. Results include route
numbers, boarding and alighting times, total journey time, walking time,
and waiting time. Yandex Maps links show the stops, including separate
pins for alighting and boarding at Elektron.

**Setup and launch.** The app was tested on Windows with Python 3.13
and uses Tkinter. Follow the [PowerShell commands](#powershell) to prepare
the GTFS files, build the CSV files, and run `gui.py`. The interface is
in Russian. Click **«Старт»** to calculate a trip using the current Moscow
time. For manual entry, select **«Ввести время вручную»** and enter a
weekday from `1` (Monday) to `7` (Sunday) and your departure time.
Run `main.py` for manual entry in the terminal.

**Schedule rules.** Saturday and Sunday are handled separately.
**«Праздничный день»** applies the Sunday schedule to the selected departure
day. The archived GTFS data is used as a recurring weekly schedule.
Arrival estimates do not account for live traffic, cancellations, or delays.

**Reference check.** For Monday at `08:00`, the expected arrival times are
`08:18` via Dom Byta, `08:19` by bus 19, and `08:26` via Elektron.

## RU

Программа на Python сравнивает три варианта поездки от общежития на
**ул. Юности, 11** до **МИЭТа на площади Шокина, 1** в Зеленограде.

| Вариант | Пешком с учётом перехода |
| --- | ---: |
| Прямой автобус 19 от остановки «Студенческая» | 4 мин |
| Пересадка на остановке «Электрон» | 6 мин |
| Пешком до «Дома быта», затем на автобусе | 12 мин |

Программа показывает все три варианта в порядке времени прихода в МИЭТ.
При равном времени прихода она отмечает все самые быстрые варианты.
В результатах указаны номера маршрутов, время посадки и высадки,
общая продолжительность поездки, время пешком и ожидание. На Яндекс
Картах для высадки и посадки на «Электроне» используются отдельные метки.

**Подготовка и запуск.** Программа проверена на Windows с Python 3.13
и использует Tkinter. Выполните [команды PowerShell](#powershell), чтобы
подготовить GTFS, создать файлы CSV и запустить `gui.py`. Нажмите
**«Старт»** для расчёта по текущему московскому времени. Для ручного
ввода выберите **«Ввести время вручную»**, укажите день недели от `1`
(понедельник) до `7` (воскресенье) и время выхода. Для ручного ввода
в терминале запустите `main.py`.

**Правила расписания.** Суббота и воскресенье учитываются отдельно.
Флажок **«Праздничный день»** применяет расписание воскресенья к выбранному
дню выхода. Расписание из сохранённого GTFS используется как повторяющийся
недельный шаблон. Расчёт не учитывает пробки, отмены и задержки в реальном времени.

**Контрольный пример.** В понедельник при выходе в `08:00` ожидаемое время
прихода в МИЭТ составляет `08:18` через «Дом быта», `08:19` на автобусе 19
и `08:26` через «Электрон».

## PowerShell

Nguồn dữ liệu · Data source · Источник данных  
[Mobility Database — Moscow Transport, mdb-3226](https://mobilitydatabase.org/feeds/gtfs/mdb-3226)  
Bản đã dùng · Snapshot used · Использованный выпуск — `mdb-3226-202606301640`

**1. Tạo thư mục · Create directories · Создайте папки**

Chạy từ thư mục gốc dự án · Run from the project root · Выполните в корне проекта.

```powershell
New-Item -ItemType Directory -Path .\raw, .\data -Force
```

**2. Chép GTFS · Copy the GTFS files · Скопируйте файлы GTFS**

- **VI:** Giải nén một bản GTFS và chép năm tệp bên dưới vào `raw`.
- **EN:** Extract one GTFS snapshot and copy the five files below into `raw`.
- **RU:** Распакуйте один выпуск GTFS и скопируйте пять файлов ниже в `raw`.

```text
raw/
├── routes.txt
├── stops.txt
├── trips.txt
├── stop_times.txt
└── calendar.txt
```

**3. Tạo CSV · Build the CSV files · Создайте файлы CSV**

```powershell
py .\scripts\01_filter_routes.py
py .\scripts\02_filter_stops.py
py .\scripts\03_build_schedule.py
```

| Kiểm tra · Check · Проверка | Số dòng · Rows · Строк |
| --- | ---: |
| `routes.csv` | 12 |
| `stops.csv` | 8 |
| `schedule.csv` | 2135 |
| `schedule.csv` — `direct` | 209 |

Các số trên áp dụng cho bản GTFS đã dùng.  
These counts apply to the snapshot listed above.  
Количество строк указано для использованного выпуска GTFS.

**4. Chạy ứng dụng · Run the app · Запустите программу**

```powershell
py .\gui.py
```

**5. Chạy terminal hoặc kiểm thử · Use the terminal or run tests · Запустите терминальную версию или тесты**

```powershell
py .\main.py
py .\test_routes.py
```