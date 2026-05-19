import tkinter as tk
from tkinter import ttk
from datetime import datetime
from PIL import Image, ImageTk
import os
import json

# ------------------- Работа с расписанием (JSON) -------------------

DEFAULT_PAIRS = [
    {"number": 1, "start": "8:30", "end": "9:55"},
    {"number": 2, "start": "10:05", "end": "11:30"},
    {"number": 3, "start": "11:40", "end": "13:05"},
    {"number": 4, "start": "13:45", "end": "15:10"},
    {"number": 5, "start": "15:20", "end": "16:45"},
    {"number": 6, "start": "16:55", "end": "18:20"},
    {"number": 7, "start": "18:30", "end": "20:00"}
]

SCHEDULE_FILE = "schedule.json"

def load_schedule():
    """Загружает расписание из JSON-файла. Если файла нет — создаёт со значениями по умолчанию."""
    if os.path.exists(SCHEDULE_FILE):
        with open(SCHEDULE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    else:
        save_schedule(DEFAULT_PAIRS)
        return DEFAULT_PAIRS.copy()

def save_schedule(pairs_list):
    """Сохраняет расписание в JSON-файл."""
    with open(SCHEDULE_FILE, "w", encoding="utf-8") as f:
        json.dump(pairs_list, f, indent=2, ensure_ascii=False)

def pairs_to_tuples(pairs_list):
    """Преобразует список словарей с номерами в два списка кортежей (начало, конец) для внутреннего использования."""
    n_pairs = []
    k_pairs = []
    for pair in pairs_list:
        start_h, start_m = map(int, pair["start"].split(":"))
        end_h, end_m = map(int, pair["end"].split(":"))
        n_pairs.append((start_h, start_m))
        k_pairs.append((end_h, end_m))
    return n_pairs, k_pairs

def pairs_to_display(pairs_list):
    """Возвращает список кортежей (номер, строка_начала, строка_конца) для отображения в основном окне."""
    return [(p["number"], p["start"], p["end"]) for p in pairs_list]

# ------------------- Главное окно -------------------

root = tk.Tk()
root.title("Калькулятор опоздания на пару")
root.geometry("600x750")
root.configure(bg='lightblue')

# Загружаем расписание
current_schedule = load_schedule()
n_pairs, k_pairs = pairs_to_tuples(current_schedule)
pairs_display = pairs_to_display(current_schedule)

# -------------- Основные элементы (без изменений) --------------
label = tk.Label(root, text='''Привет, студент! 
Этот помощник подскажет, 
сколько времени у тебя осталось 
до начала пары''', font=("Arial", 16), background='lightblue')
label.pack(pady=10)

def on_button_click():
    label.config(text="""Ты вводишь в ячейках время начала пары
СЕГОДНЯШНЕГО ДНЯ в формате 00:00, 
а программа выдаёт, сколько у тебя осталось времени!

Важно: если пара начинается 
до 8:30 или после 20:00, советую обратиться в суд""", font=('Arial', 13), background='lightblue')

button1 = tk.Button(root, text="Как это работает?", command=on_button_click,
                    font=("Arial", 14), background='pink')
button1.pack(pady=10)

# Поля для ввода времени
frame = tk.Frame(root, bg='lightblue')
frame.pack(pady=10)
vcmd = (root.register(lambda P: P.isdigit() and len(P) <= 2 or P == ""), "%P")

entry1 = tk.Entry(frame, validate="key", validatecommand=vcmd, width=2, font=("Arial", 30))
input_time = tk.Label(frame, text=":", font=('Arial', 30), bg='lightblue')
entry2 = tk.Entry(frame, validate="key", validatecommand=vcmd, width=2, font=("Arial", 30))
entry1.pack(side=tk.LEFT)
input_time.pack(side=tk.LEFT)
entry2.pack(side=tk.LEFT)

def on_entry1_change(event):
    if len(entry1.get()) == 2:
        entry2.focus_set()
entry1.bind("<KeyRelease>", on_entry1_change)

# Изображения (функция без изменений)
def show_image_in_popup(popup, image_path, width=400, height=300):
    try:
        if os.path.exists(image_path):
            img = Image.open(image_path)
            img = img.resize((width, height), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            img_label = tk.Label(popup, image=photo)
            img_label.image = photo
            img_label.pack(pady=10)
        else:
            tk.Label(popup, text=f"[Картинка не найдена: {image_path}]",
                     font=("Arial", 12), fg="red").pack(pady=10)
    except Exception as e:
        tk.Label(popup, text=f"Ошибка загрузки картинки: {e}",
                 font=("Arial", 12), fg="red").pack(pady=10)

def late(t):
    popup = tk.Toplevel(root)
    popup.title("Твой мем на сегодня")
    popup.geometry("600x700")
    popup.grab_set()

    now = datetime.now()
    current = (now.hour, now.minute)
    m_current = current[0] * 60 + current[1]

    if m_current >= 20 * 60:
        text = "Все пары уже закончились :)"
        label_text = tk.Label(popup, text=text, font=("Arial", 16), wraplength=500)
        label_text.pack(pady=10)
        show_image_in_popup(popup, "sleep-time.gif")
        return

    if t in n_pairs:
        idx = n_pairs.index(t)
        start_h, start_m = n_pairs[idx]
        end_h, end_m = k_pairs[idx]
        start_min = start_h * 60 + start_m
        end_min = end_h * 60 + end_m

        if m_current > end_min:
            if idx + 1 < len(n_pairs):
                next_start = n_pairs[idx + 1]
                text = f"""Пара №{idx+1} ({start_h:02d}:{start_m:02d} – {end_h:02d}:{end_m:02d}) уже закончилась!
Следующая пара №{idx+2} начнётся в {next_start[0]:02d}:{next_start[1]:02d}"""
            else:
                text = f"""Пара №{idx+1} ({start_h:02d}:{start_m:02d} – {end_h:02d}:{end_m:02d}) уже закончилась!
Это была последняя пара на сегодня."""
            label_text = tk.Label(popup, text=text, font=("Arial", 16), wraplength=500)
            label_text.pack(pady=10)
            show_image_in_popup(popup, "sad.jpg")

        elif start_min <= m_current <= end_min:
            diff = m_current - start_min
            text = f"""Пара №{idx+1} началась в {start_h:02d}:{start_m:02d}
Ты опоздал(а) на {diff} минут!"""
            label_text = tk.Label(popup, text=text, font=("Arial", 16), wraplength=500)
            label_text.pack(pady=10)
            show_image_in_popup(popup, "late.jpg")

        else:
            diff = start_min - m_current
            hours = diff // 60
            minutes = diff % 60
            if hours > 0:
                time_str = f"{hours} ч {minutes} мин"
            else:
                time_str = f"{minutes} мин"
            text = f"""Пара №{idx+1} начнётся в {start_h:02d}:{start_m:02d}
До начала пары осталось: {time_str}
Успеваешь!"""
            label_text = tk.Label(popup, text=text, font=("Arial", 16), wraplength=500)
            label_text.pack(pady=10)
            show_image_in_popup(popup, "ontime.jpg")
    else:
        text = f"Пары, начинающейся в {t[0]:02d}:{t[1]:02d}, нет в расписании."
        label_text = tk.Label(popup, text=text, font=("Arial", 16), wraplength=500)
        label_text.pack(pady=10)
        show_image_in_popup(popup, "ye.jpg")

def show_input():
    hour_str = entry1.get().strip()
    minute_str = entry2.get().strip()

    if not hour_str or not minute_str:
        err = tk.Toplevel(root)
        err.title("Ошибка")
        err.geometry("300x150")
        tk.Label(err, text="Пожалуйста, введите часы и минуты!", font=("Arial", 12)).pack(pady=20)
        tk.Button(err, text="OK", command=err.destroy).pack()
        return

    try:
        hour = int(hour_str)
        minute = int(minute_str)
        if hour < 0 or hour > 23 or minute < 0 or minute > 59:
            raise ValueError
        late((hour, minute))
    except ValueError:
        err = tk.Toplevel(root)
        err.title("Ошибка")
        err.geometry("300x150")
        tk.Label(err, text="Некорректное время!\nВведите часы (0-23) и минуты (0-59).",
                 font=("Arial", 12)).pack(pady=20)
        tk.Button(err, text="OK", command=err.destroy).pack()

button2 = tk.Button(root, text="Рассчитать время", command=show_input,
                    font=("Arial", 16), fg='white', background='black')
button2.pack(pady=10)

# ---------- Фрейм для отображения расписания (будет обновляться) ----------
schedule_frame = tk.Frame(root, bg='lightblue', bd=2, relief=tk.GROOVE)
schedule_frame.pack(pady=5, padx=10, fill=tk.X)

def update_schedule_display():
    """Обновляет содержимое schedule_frame на основе глобального pairs_display"""
    for widget in schedule_frame.winfo_children():
        widget.destroy()
    tk.Label(schedule_frame, text="Расписание пар", font=("Arial", 14, "bold"),
             bg='lightblue').pack(pady=5)
    for num, start, end in pairs_display:
        tk.Label(schedule_frame,
                 text=f"Пара {num}: {start} – {end}",
                 font=("Arial", 12), bg='lightblue').pack()

# ---------- Редактирование расписания ----------
def open_edit_window():
    """Окно для редактирования расписания (кнопки внизу)"""
    edit_win = tk.Toplevel(root)
    edit_win.title("Редактирование расписания")
    edit_win.geometry("500x500")
    edit_win.grab_set()

    # Основной фрейм для содержимого
    main_frame = tk.Frame(edit_win)
    main_frame.pack(fill="both", expand=True)

    # Фрейм для списка пар (с прокруткой)
    list_frame = tk.Frame(main_frame)
    list_frame.pack(fill="both", expand=True)

    canvas = tk.Canvas(list_frame)
    scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Загружаем текущие данные
    local_pairs = load_schedule()

    rows = []

    def refresh_rows():
        for widget in scrollable_frame.winfo_children():
            widget.destroy()
        rows.clear()

        # Заголовки
        header = tk.Frame(scrollable_frame)
        header.pack(fill="x", pady=2)
        tk.Label(header, text="№", width=4, font=("Arial", 10, "bold")).pack(side="left", padx=5)
        tk.Label(header, text="Начало (ЧЧ:ММ)", width=12, font=("Arial", 10, "bold")).pack(side="left", padx=5)
        tk.Label(header, text="Конец (ЧЧ:ММ)", width=12, font=("Arial", 10, "bold")).pack(side="left", padx=5)
        tk.Label(header, text="", width=6).pack(side="left")

        for idx, pair in enumerate(local_pairs):
            row_frame = tk.Frame(scrollable_frame)
            row_frame.pack(fill="x", pady=2)

            num_label = tk.Label(row_frame, text=str(pair["number"]), width=4, font=("Arial", 10))
            num_label.pack(side="left", padx=5)

            start_entry = tk.Entry(row_frame, width=8, font=("Arial", 10))
            start_entry.insert(0, pair["start"])
            start_entry.pack(side="left", padx=5)

            end_entry = tk.Entry(row_frame, width=8, font=("Arial", 10))
            end_entry.insert(0, pair["end"])
            end_entry.pack(side="left", padx=5)

            def delete_callback(i=idx):
                if len(local_pairs) > 1:
                    del local_pairs[i]
                    for new_idx, p in enumerate(local_pairs, start=1):
                        p["number"] = new_idx
                    refresh_rows()
                else:
                    tk.messagebox.showwarning("Внимание", "Нельзя удалить последнюю пару!")

            del_btn = tk.Button(row_frame, text="Удалить", command=delete_callback, bg="salmon")
            del_btn.pack(side="left", padx=5)

            rows.append((row_frame, start_entry, end_entry))

    def add_pair():
        last_num = local_pairs[-1]["number"] if local_pairs else 0
        new_pair = {"number": last_num + 1, "start": "00:00", "end": "00:00"}
        local_pairs.append(new_pair)
        refresh_rows()

    def save_changes():
        new_pairs = []
        for idx, (_, start_entry, end_entry) in enumerate(rows):
            start_str = start_entry.get().strip()
            end_str = end_entry.get().strip()
            try:
                start_h, start_m = map(int, start_str.split(":"))
                end_h, end_m = map(int, end_str.split(":"))
                if not (0 <= start_h <= 23 and 0 <= start_m <= 59 and 0 <= end_h <= 23 and 0 <= end_m <= 59):
                    raise ValueError
            except:
                tk.messagebox.showerror("Ошибка", f"Некорректный формат времени в паре {idx+1}.\nИспользуйте ЧЧ:ММ (например, 08:30)")
                return
            new_pairs.append({"number": idx+1, "start": start_str, "end": end_str})
        save_schedule(new_pairs)
        global current_schedule, n_pairs, k_pairs, pairs_display
        current_schedule = new_pairs
        n_pairs, k_pairs = pairs_to_tuples(current_schedule)
        pairs_display = pairs_to_display(current_schedule)
        update_schedule_display()
        edit_win.destroy()
        tk.messagebox.showinfo("Успех", "Расписание обновлено!")

    # Кнопки — теперь точно снизу
    btn_frame = tk.Frame(main_frame)
    btn_frame.pack(side="bottom", fill="x", pady=10)
    tk.Button(btn_frame, text="Добавить пару", command=add_pair, bg="lightgreen").pack(side="left", padx=5, expand=True)
    tk.Button(btn_frame, text="Сохранить", command=save_changes, bg="lightblue").pack(side="left", padx=5, expand=True)
    tk.Button(btn_frame, text="Отмена", command=edit_win.destroy).pack(side="left", padx=5, expand=True)

    refresh_rows()

# Кнопка для вызова редактора расписания
edit_btn = tk.Button(root, text="✏ Редактировать расписание", command=open_edit_window,
                     font=("Arial", 12), bg="yellow")
edit_btn.pack(pady=5)

# Часы текущего времени
clock_label = tk.Label(root, text="", font=("Helvetica", 16), bg='lightblue')
clock_label.pack(pady=10)

def update_time():
    current_time = datetime.now().strftime("%H:%M:%S")
    clock_label.config(text=f"Текущее время: {current_time}")
    root.after(1000, update_time)

update_time()

# Первоначальное отображение расписания
update_schedule_display()

root.mainloop()
