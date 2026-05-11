import tkinter as tk
from tkinter import ttk
from datetime import datetime
from PIL import Image, ImageTk
import os

# Создаём главное окно
root = tk.Tk()
root.title("Калькулятор опоздания на пару")
root.geometry("600x750")
root.configure(bg='lightblue')


# ------------- Основные элементы -------------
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

#Поля для ввода времени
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


n_pairs = [(8, 30), (10, 5), (11, 40), (13, 45), (15, 20), (16, 55), (18, 30)]  # начало пар
k_pairs = [(9, 55), (11, 30), (13, 5), (15, 10), (16, 45), (18, 20), (20, 0)]   # конец пар


#            Изображения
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

def late(t): #кортеж (час, минута) - ввод пользователя
    popup = tk.Toplevel(root)
    popup.title("Твой мем на сегодня")
    popup.geometry("600x700")
    popup.grab_set()

    now = datetime.now()
    current = (now.hour, now.minute)
    m_current = current[0] * 60 + current[1]


    if m_current >= 20 * 60: # Последняя пара заканчивается в 20:00
        text = "Все пары уже закончились :)"
        label_text = tk.Label(popup, text=text, font=("Arial", 16), wraplength=500)
        label_text.pack(pady=10)
        show_image_in_popup(popup, "sleep-time.gif")   # картинка для случая "все пары кончились"
        return

    if t in n_pairs:
        idx = n_pairs.index(t)
        start_h, start_m = n_pairs[idx]
        end_h, end_m = k_pairs[idx]
        start_min = start_h * 60 + start_m
        end_min = end_h * 60 + end_m

        if m_current > end_min: #пара закончилась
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

        elif start_min <= m_current <= end_min: #опоздание
            diff = m_current - start_min
            text = f"""Пара №{idx+1} началась в {start_h:02d}:{start_m:02d}
Ты опоздал(а) на {diff} минут!
Бегом на пару!"""
            label_text = tk.Label(popup, text=text, font=("Arial", 16), wraplength=500)
            label_text.pack(pady=10)
            show_image_in_popup(popup, "late.jpg")

        else:  # m_current < start_min – пара ещё не началась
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
        # Нет пары с таким временем начала
        text = f"Пары, начинающейся в {t[0]:02d}:{t[1]:02d}, нет в расписании."
        label_text = tk.Label(popup, text=text, font=("Arial", 16), wraplength=500)
        label_text.pack(pady=10)
        show_image_in_popup(popup, "ye.jpg")

def show_input():
    """Считывает введённое время и вызывает late()"""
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


#           Расписание
schedule_frame = tk.Frame(root, bg='lightblue', bd=2, relief=tk.GROOVE)
schedule_frame.pack(pady=5, padx=10, fill=tk.X)

tk.Label(schedule_frame, text="Расписание пар", font=("Arial", 14, "bold"),
         bg='lightblue').pack(pady=5)

pairs = [
    (1, "8:30", "9:55"),
    (2, "10:05", "11:30"),
    (3, "11:40", "13:05"),
    (4, "13:45", "15:10"),
    (5, "15:20", "16:45"),
    (6, "16:55", "18:20"),
    (7, "18:30", "20:00")
]

for pair in pairs:
    tk.Label(schedule_frame,
             text=f"Пара {pair[0]}: {pair[1]} – {pair[2]}",
             font=("Arial", 12), bg='lightblue').pack()


#       Часы текущего времени
clock_label = tk.Label(root, text="", font=("Helvetica", 16), bg='lightblue')
clock_label.pack(pady=10)

def update_time():
    current_time = datetime.now().strftime("%H:%M:%S")
    clock_label.config(text=f"Текущее время: {current_time}")
    root.after(1000, update_time)

update_time()

# Запуск главного цикла
root.mainloop()
