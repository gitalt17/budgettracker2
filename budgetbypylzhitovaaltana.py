import tkinter as tk
from tkinter import messagebox

# Главное окно
root = tk.Tk()
root.title("Трекер личного бюджета")
root.geometry("450x600")
root.configure(bg="#f0f8ff")  # светло-голубой фон

# Заголовок
title = tk.Label(root, text="Трекер личного бюджета", font=("Arial", 18, "bold"), bg="#f0f8ff")
title.pack(pady=10)

# Функция расчёта бюджета и отображения "графика"
def calculate_budget():
    try:
        income = float(entry_income.get())
        food = float(entry_food.get())
        housing = float(entry_housing.get())
        transport = float(entry_transport.get())
        entertainment = float(entry_entertainment.get())

        expenses = [food, housing, transport, entertainment]
        categories = ["Еда", "Жильё", "Транспорт", "Развлечения"]

        total_expenses = sum(expenses)
        money_left = income - total_expenses

        result_text = f"Общие расходы: {total_expenses} ₽\nОсталось денег: {money_left} ₽"

        if money_left > 0:
            result_text += "\nВы откладываете деньги 👍"
        elif money_left == 0:
            result_text += "\nВаш бюджет сбалансирован"
        else:
            result_text += "\nВы тратите больше чем зарабатываете ⚠️"

        label_result.config(text=result_text)

        # Очистка старого графика
        for widget in frame_chart.winfo_children():
            widget.destroy()

        # Подпись над "графиком"
        tk.Label(frame_chart, text="Распределение расходов", font=("Arial", 12, "bold"), bg="#f0f8ff").pack(pady=5)

        # Построение полосок вместо графика
        colors = ["#ff9999", "#66b3ff", "#99ff99", "#ffcc99"]
        max_width = 300  # максимальная длина полоски
        max_expense = max(expenses + [1])  # чтобы не делить на ноль

        for i, category in enumerate(categories):
            bar_width = int(expenses[i] / max_expense * max_width)
            bar = tk.Label(frame_chart, bg=colors[i], width=bar_width//10, height=1)
            bar.pack(pady=2)
            tk.Label(frame_chart, text=f"{category}: {expenses[i]} ₽", bg="#f0f8ff").pack()

    except ValueError:
        messagebox.showerror("Ошибка", "Введите числа во все поля!")

# Функция очистки полей
def reset_fields():
    entry_income.delete(0, tk.END)
    entry_food.delete(0, tk.END)
    entry_housing.delete(0, tk.END)
    entry_transport.delete(0, tk.END)
    entry_entertainment.delete(0, tk.END)
    label_result.config(text="")
    for widget in frame_chart.winfo_children():
        widget.destroy()

# Поля ввода
fields = [
    ("Доход:", "entry_income"),
    ("Еда:", "entry_food"),
    ("Жильё:", "entry_housing"),
    ("Транспорт:", "entry_transport"),
    ("Развлечения:", "entry_entertainment")
]

entry_income = tk.Entry(root, font=("Arial", 12), bd=3, relief="groove")
entry_food = tk.Entry(root, font=("Arial", 12), bd=3, relief="groove")
entry_housing = tk.Entry(root, font=("Arial", 12), bd=3, relief="groove")
entry_transport = tk.Entry(root, font=("Arial", 12), bd=3, relief="groove")
entry_entertainment = tk.Entry(root, font=("Arial", 12), bd=3, relief="groove")

entries = [entry_income, entry_food, entry_housing, entry_transport, entry_entertainment]

for i, (label_text, _) in enumerate(fields):
    tk.Label(root, text=label_text, font=("Arial", 12), bg="#f0f8ff").pack(pady=(5,0))
    entries[i].pack(pady=5)

# Кнопки
tk.Button(root, text="Рассчитать", font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white", activebackground="#45a049",
          command=calculate_budget).pack(pady=10)

tk.Button(root, text="Сбросить", font=("Arial", 12, "bold"),
          bg="#f44336", fg="white", activebackground="#da190b",
          command=reset_fields).pack(pady=5)

# Метка для вывода результата
label_result = tk.Label(root, text="", justify="left", font=("Arial", 12),
                        bg="#e6f2ff", bd=2, relief="sunken", padx=10, pady=10)
label_result.pack(pady=10)

# Фрейм для "графика"
frame_chart = tk.Frame(root, bg="#f0f8ff")
frame_chart.pack()

# Запуск окна
root.mainloop()
