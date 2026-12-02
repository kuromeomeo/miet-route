# Как быстрее добраться до МИЭТа?

[Русский](#ru) | [Tiếng Việt](#vi) | [English](#en)

## RU

Приложение на Python помогает выбрать самый быстрый способ добраться
до МИЭТа из общежития на ул. Юности, 11 в Зеленограде. Варианты
сортируются по времени прихода в университет на площади Шокина, 1.

### Три способа добраться до МИЭТа

1. **На автобусе 19 без пересадки.** От общежития пройдите 3 минуты до
   остановки «Студенческая». Сядьте на автобус 19, выйдите на остановке
   «МИЭТ» и пройдите ещё 1 минуту до университета.
   **Всего пешком: 4 минуты.**
2. **С пересадкой на «Электроне».** Пройдите 3 минуты до
   «Студенческой» и доедьте до «Электрона». После выхода перейдите
   дорогу за 2 минуты и сядьте на второй автобус на противоположной
   остановке. Выйдите на остановке «МИЭТ» и пройдите ещё 1 минуту
   до университета. **Всего пешком с учётом перехода: 6 минут.**
3. **На автобусе от «Дома быта».** Пройдите 11 минут от общежития
   по Яблоневой аллее до остановки «Дом быта». Доедьте до остановки
   «МИЭТ» и пройдите ещё 1 минуту до университета.
   **Всего пешком: 12 минут.**

Самый быстрый вариант зависит от расписания автобусов. При сравнении
времени прихода в университет приложение учитывает ожидание и время
в автобусе.

Для каждого варианта показаны время посадки, высадки и прихода в МИЭТ,
общая продолжительность поездки и ожидание. Если несколько вариантов
дают одинаковое самое раннее время прихода, приложение отмечает их все.
Рядом с результатами открывается интерактивная карта с остановками
и схематичными линиями. Для высадки и посадки на «Электроне» есть две
отдельные метки.

### Подготовка и запуск

1. Установите Python 3 и Microsoft Edge WebView2 Runtime. Проект проверен
   на Windows с Python 3.13.
2. Скачайте ZIP из [Mobility Database, набор Москвы mdb-3226](https://mobilitydatabase.org/feeds/gtfs/mdb-3226).
   Для проверки использован выпуск `mdb-3226-202606301640`.
3. Откройте PowerShell в корне проекта, где находится `main.py`, и создайте
   две папки:

   ```powershell
   New-Item -ItemType Directory -Path .\raw, .\data -Force
   ```

4. Распакуйте ZIP. Скопируйте `routes.txt`, `stops.txt`, `trips.txt`,
   `stop_times.txt` и `calendar.txt` из одного выпуска GTFS в папку `raw`.
   Выполните команды по порядку:

   ```powershell
   py .\scripts\01_filter_routes.py
   py .\scripts\02_filter_stops.py
   py .\scripts\03_build_schedule.py
   ```

   Для указанного выпуска ожидаются 12 маршрутов, 8 остановок и 2 135 строк
   расписания, из них 209 для прямого автобуса 19.

5. Создайте окружение Python и установите pywebview:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install pywebview
   ```

6. Запустите приложение:

   ```powershell
   .\.venv\Scripts\python.exe .\gui_web.py
   ```

### Как пользоваться

- Нажмите **«Старт»**, чтобы рассчитать поездку на текущее московское время.
- Выберите **«Ввести время вручную»**, чтобы указать день от `1`
  (понедельник) до `7` (воскресенье) и время выхода.
- Выберите **«Праздничный день»**, чтобы применить расписание воскресенья
  к выбранному дню выхода.

Виджету Конструктора Яндекс Карт требуется интернет. Ключ Static API
не нужен. Расчёт поездки использует локальные CSV и работает без интернета.
Время прихода рассчитано по повторяющемуся недельному расписанию GTFS.
Суббота и воскресенье учитываются отдельно. Расчёт не учитывает пробки,
отмены и задержки в реальном времени.

### Проверка

Выберите **понедельник, `08:00`** и снимите флажок праздничного дня.
Ожидаемое время прихода в МИЭТ: **08:18** через «Дом быта», **08:19**
на автобусе 19 и **08:26** через «Электрон».

```powershell
py .\main.py
py .\test_routes.py
```

Первая команда запускает ручной ввод в терминале. Вторая запускает пять
групп проверок. При успехе в терминале появятся пять строк `ОК:`.

### Планы развития

- Добавить статическую карту в приложение, чтобы расположение остановок и три варианта маршрута были доступны без Интернета.

- Показывать прибытие автобусов в реальном времени при наличии подходящего источника данных. Сейчас GTFS содержит только плановое расписание.

- Искать удобный пешеходный путь до остановок «Студенческая» и «Дом быта», если привычный путь перекрыт или неудобен из-за погоды.

- Предупреждать о слишком короткой пересадке на «Электроне» и предлагать вариант с большим запасом времени.

- Добавить выбор приоритета: приехать раньше, меньше идти пешком или меньше ждать автобус.

## VI

Ứng dụng Python giúp bạn chọn cách đến trường МИЭТ sớm nhất từ ký túc xá
ở ул. Юности, 11, Зеленоград. Chương trình xếp hạng theo giờ vào trường
tại площадь Шокина, 1.

### Ba cách đến МИЭТ

1. **Bắt xe 19 đi thẳng.** Từ ký túc xá, đi bộ 3 phút đến Студенческая.
   Lên xe 19, xuống tại trạm МИЭТ rồi đi bộ 1 phút vào trường.
   **Tổng thời gian đi bộ: 4 phút.**
2. **Đổi xe ở Электрон.** Đi bộ 3 phút đến Студенческая và bắt xe đến
   Электрон. Sau khi xuống, dành 2 phút qua đường để đón xe ở trạm đối
   diện. Xuống tại trạm МИЭТ rồi đi bộ 1 phút vào trường.
   **Tổng thời gian đi bộ và qua đường: 6 phút.**
3. **Đi bộ đến Дом быта rồi bắt xe.** Từ ký túc xá, đi bộ 11 phút dọc
   Яблоневая аллея tới Дом быта. Bắt xe đến trạm МИЭТ rồi đi bộ 1 phút
   vào trường. **Tổng thời gian đi bộ: 12 phút.**

Phương án nhanh nhất phụ thuộc vào giờ xe. Ứng dụng tính cả thời gian
chờ và thời gian ngồi xe để so sánh giờ bạn vào trường.

Mỗi phương án có giờ lên xe, xuống xe, vào trường, tổng thời gian và thời
gian chờ. Khi hai phương án đến cùng giờ và sớm nhất, ứng dụng đánh dấu
cả hai. Bản đồ tương tác bên cạnh kết quả có ghim trạm và các đường minh
họa. Hai phía của Электрон có hai ghim riêng.

### Chuẩn bị và chạy

1. Cài Python 3 và Microsoft Edge WebView2 Runtime. Dự án được kiểm tra
   trên Windows với Python 3.13.
2. Tải ZIP từ [Mobility Database, bộ Moscow mdb-3226](https://mobilitydatabase.org/feeds/gtfs/mdb-3226).
   Bản dùng để đối chiếu trong dự án là `mdb-3226-202606301640`.
3. Mở PowerShell ở thư mục gốc của dự án, nơi có `main.py`, và tạo hai
   thư mục:

   ```powershell
   New-Item -ItemType Directory -Path .\raw, .\data -Force
   ```

4. Giải nén ZIP. Chép `routes.txt`, `stops.txt`, `trips.txt`,
   `stop_times.txt` và `calendar.txt` từ cùng một bản GTFS vào `raw`.
   Chạy lần lượt:

   ```powershell
   py .\scripts\01_filter_routes.py
   py .\scripts\02_filter_stops.py
   py .\scripts\03_build_schedule.py
   ```

   Với bản GTFS trên, kết quả là 12 tuyến, 8 điểm dừng và 2.135 dòng lịch,
   trong đó có 209 dòng cho xe 19 đi thẳng.

5. Tạo môi trường Python và cài pywebview:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install pywebview
   ```

6. Mở ứng dụng:

   ```powershell
   .\.venv\Scripts\python.exe .\gui_web.py
   ```

### Sử dụng

- Bấm **«Старт»** để tính theo giờ Moscow tại thời điểm bấm.
- Chọn **«Ввести время вручную»** để nhập thứ từ `1` (thứ Hai) đến `7`
  (Chủ nhật) và giờ rời ký túc xá.
- Chọn **«Праздничный день»** để dùng mẫu Chủ nhật cho ngày khởi hành đã chọn.

Bản đồ Yandex cần Internet và dùng widget từ Map Constructor, không cần
khóa Static API. Phần tính giờ đọc CSV trên máy và chạy được khi mất mạng.
Giờ đến là dự kiến theo lịch GTFS lặp hằng tuần. Lịch thứ Bảy và Chủ nhật
được giữ riêng. Kết quả chưa tính tắc đường, chuyến hủy hoặc chuyến chậm
trong thực tế.

### Kiểm tra

Nhập **thứ Hai, `08:00`**, bỏ chọn ngày lễ. Giờ vào trường dự kiến là
**08:18** qua Дом быта, **08:19** bằng xe 19 và **08:26** qua Электрон.

```powershell
py .\main.py
py .\test_routes.py
```

Lệnh đầu mở chế độ nhập tay trong terminal. Lệnh sau chạy năm nhóm
kiểm thử. Nếu tất cả đạt, terminal in năm dòng `ОК:`.

### Hướng phát triển

- Thêm bản đồ tĩnh lưu trong ứng dụng để vẫn xem được vị trí các trạm và ba phương án khi không có Internet.

- Hiển thị xe sắp đến theo thời gian thực nếu có nguồn dữ liệu phù hợp. Giờ trong lịch GTFS hiện nay chỉ là giờ dự kiến.

- Tìm lối đi bộ phù hợp nhất tới Студенческая hoặc Дом быта, đặc biệt khi một tuyến đường bị chắn hoặc khó đi vì thời tiết.

- Cảnh báo khi chuyến nối tại Электрон quá sát giờ, đồng thời đề xuất chuyến khác có thời gian chuyển trạm thoải mái hơn.

- Cho phép chọn ưu tiên cá nhân, chẳng hạn đến sớm nhất, đi bộ ít nhất hoặc chờ xe ít nhất.

## EN

This Python app helps you find the earliest way to reach MIET from the
dormitory at 11 Yunosti Street in Zelenograd. It ranks the options by
arrival time at the university at 1 Shokina Square.

### Three ways to reach MIET

1. **Take bus 19 directly.** Walk 3 minutes from the dormitory to
   Studencheskaya. Take bus 19 to the MIET stop, then walk 1 minute to
   the university. **Total walking time: 4 minutes.**
2. **Change buses at Elektron.** Walk 3 minutes to Studencheskaya and
   take a bus to Elektron. Allow 2 minutes to cross the road to the
   opposite stop and catch a second bus. Get off at the MIET stop and
   walk 1 minute to the university. **Total walking and crossing time:
   6 minutes.**
3. **Walk to Dom Byta and catch a bus.** Walk 11 minutes along
   Yablonevaya Alley from the dormitory to Dom Byta. Take a bus to the
   MIET stop, then walk 1 minute to the university.
   **Total walking time: 12 minutes.**

The fastest option depends on the bus schedule. The app includes
waiting and riding time when comparing university arrival times.

Each option shows boarding, alighting and university arrival times,
along with total journey time and waiting time. The app marks every
option tied for fastest. The interactive map beside the results shows
stop markers and illustrative lines, with separate markers for the two
sides of Elektron.

### Setup and launch

1. Install Python 3 and Microsoft Edge WebView2 Runtime. The project was
   tested on Windows with Python 3.13.
2. Download the ZIP from [Mobility Database, Moscow feed mdb-3226](https://mobilitydatabase.org/feeds/gtfs/mdb-3226).
   The reference snapshot is `mdb-3226-202606301640`.
3. Open PowerShell in the project root, where `main.py` is located, and
   create these folders:

   ```powershell
   New-Item -ItemType Directory -Path .\raw, .\data -Force
   ```

4. Extract the ZIP. Copy `routes.txt`, `stops.txt`, `trips.txt`,
   `stop_times.txt` and `calendar.txt` from the same GTFS snapshot into
   `raw`. Run these commands in order:

   ```powershell
   py .\scripts\01_filter_routes.py
   py .\scripts\02_filter_stops.py
   py .\scripts\03_build_schedule.py
   ```

   The reference snapshot produces 12 routes, 8 stops and 2,135 schedule
   rows, including 209 for direct bus 19.

5. Create a Python environment and install pywebview:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install pywebview
   ```

6. Launch the app:

   ```powershell
   .\.venv\Scripts\python.exe .\gui_web.py
   ```

### Use the app

- Click **«Старт»** to calculate a trip using the current Moscow time.
- Select **«Ввести время вручную»** to enter a day from `1` (Monday) to `7`
  (Sunday) and your departure time.
- Select **«Праздничный день»** to use the Sunday schedule for the selected
  departure day.

The Yandex Map Constructor widget requires Internet access and uses no
Static API key. Trip calculations use local CSV files and work offline.
Arrival times are estimates based on a recurring weekly GTFS schedule.
Saturday and Sunday have separate schedules. The app does not account
for live traffic, cancellations or delays.

### Verify the results

Select **Monday, `08:00`**, with holiday mode off. The expected
university arrival times are **08:18** via Dom Byta, **08:19** by bus 19
and **08:26** via Elektron.

```powershell
py .\main.py
py .\test_routes.py
```

The first command opens manual entry in the terminal. The second runs
five test groups. A successful test run prints five `ОК:` lines.

### Future improvements

- Add a static map stored with the application so users can view the stops and all three options without an Internet connection.

- Show real-time bus arrivals if a suitable data source becomes available. The current GTFS timetable provides scheduled times only.

- Find a suitable walking route to Студенческая or Дом быта when a path is blocked or difficult to use in bad weather.

- Warn when a connection at Электрон leaves very little time to cross the road and suggest a more comfortable alternative.

- Let users choose a preference such as earliest arrival, least walking or shortest wait.