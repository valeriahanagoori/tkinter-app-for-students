import tkinter as tk
from tkinter import ttk
from datetime import datetime
from PIL import Image, ImageTk
# Создаём главное окно
root = tk.Tk()
root.title("Калькулятор опоздания на пару")
root.geometry("500x600")
root.configure(bg='lightblue')



# Надпись для вывода результатов
label = tk.Label(root, text='''Привет, студент! 
Этот помощник подскажет, 
сколько времени у тебя осталось 
до начала пары''', font=("Arial", 16), background='lightblue')
label.pack(pady=10)
description = tk.Label(root,text="Как это работает?", font=('Arial',13),background='lightblue')
description.pack(pady=10)

# Функция для первой кнопки
def on_button_click():
    description.config(text="""Ты вводишь в ячейках время начала пары
    СЕГОДНЯШНЕГО ДНЯ, а программа выдаёт, 
    сколько у тебя осталось времени!
    
    Важно: если пара начинается 
    до 8:00 или после 20:00, советую обратиться в суд""", font=('Arial',13), background='lightblue')

button1 = tk.Button(root, text="Описание", command=on_button_click, font=("Arial", 14),background='pink')
button1.pack(pady=40)

#поля для ввода времени
frame = tk.Frame(root)
frame.pack()
entry1 = tk.Entry(frame,width=2, font=("Arial", 30))
input_time = tk.Label(frame,text=":", font=('Arial',30))
entry2 = tk.Entry(frame,width=2,font=("Arial", 30))
entry1.pack(side=tk.LEFT) # два поля в одной строке
input_time.pack(side=tk.LEFT)
entry2.pack(side=tk.LEFT)


#         Можно сделать рандомные картинки, но мне лень искать столько мемов
def late(t):
    h = int(t.total_seconds() / 3600)
    m = int(t.total_seconds()/60 - h*60)
    popup = tk.Toplevel(root)
    popup.title("Твой мем на сегодня")
    popup.geometry("600x700")
    popup.grab_set()


    if h==0 and m == 0:
        # Добавляем текст
        label_text = tk.Label(popup, text=f"Пара началась прямо сейчас!!!", font=("Arial", 20))
        label_text.pack(pady=10)
        # Добавляем фото
        resized = Image.open("late.jpg").resize((500, 500))
        img = ImageTk.PhotoImage(resized)
        label_img = tk.Label(popup, image=img)
        label_img.image = img  # чтобы картинка не исчезла
        label_img.pack(pady=10)

    elif t.total_seconds()<0:
        label_text = tk.Label(popup, text=f"""Ты опоздал на {abs(h)}ч {abs(m)}м
(звуки грустного тромбона: уа-уа-уа)""", font=("Arial", 20))
        label_text.pack(pady=10)
        resized = Image.open("sad.jpg").resize((500, 500))
        img = ImageTk.PhotoImage(resized)
        label_img = tk.Label(popup, image=img)
        label_img.image = img  # чтобы картинка не исчезла
        label_img.pack(pady=10)
    elif h==0:
        label_text = tk.Label(popup, text=f"""Ты опаздываешь! \nУ тебя осталось всего {m}м, поторопись!""", font=("Arial", 17))
        label_text.pack(pady=10)
        resized = Image.open("ontime.jpg").resize((500, 500))
        img = ImageTk.PhotoImage(resized)
        label_img = tk.Label(popup, image=img)
        label_img.image = img
        label_img.pack(pady=10)
    else:
        # Добавляем текст
        label_text = tk.Label(popup, text=f"""Расслабься, ты успеваешь на пару. 
        У тебя ещё целых {h}ч {m}м""", font=("Arial", 20))
        label_text.pack(pady=10)
        # Добавляем фото
        resized = Image.open("ye.jpg").resize((500, 500))
        img = ImageTk.PhotoImage(resized)
        label_img = tk.Label(popup, image=img)
        label_img.image = img  # чтобы картинка не исчезла
        label_img.pack(pady=10)
    # Кнопка закрытия
    button_close = tk.Button(popup, text="Закрыть", command=popup.destroy,font=("Arial", 16))
    button_close.pack(pady=10)


def show_input():
    user_input1 = entry1.get()
    user_input2 = entry2.get()
    lesson = datetime(datetime.now().year, datetime.now().month, datetime.now().day,int(user_input1),int(user_input2),0)
    time = datetime.now()
    diff = lesson-time
    late(diff)

button2 = tk.Button(root, text="Рассчитать время", command=show_input, font=("Arial", 16),fg='white', background='black')
button2.pack(pady=10)

# # Многострочное поле ввода
# text = tk.Text(root, height=5, width=30, font=("Arial", 12))
# text.pack(pady=10)
#
# # Функция для показа текста
# def show_text():
#     text_content = text.get("1.0", "end-1c")
#     label.config(text=f"Текст: {text_content}")
#
# button3 = tk.Button(root, text="Показать текст", command=show_text)
# button3.pack(pady=10)


def update_time():
    current_time = datetime.now().strftime("%H:%M:%S")
    clock_label.config(text=f"Текущее время: {current_time}")
    root.after(1000, update_time)  # Обновление каждые 1000 миллисекунд (1 секунда)


clock_label = tk.Label(root, text="", font=("Helvetica", 16))
clock_label.pack(padx=20, pady=20)

update_time()

# Запуск главного цикла
root.mainloop()