import csv
import matplotlib.pyplot as plt
from datetime import datetime

filename = 'ТП2.txt'
pension_data = []

try:
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)  # Пропускаем заголовок

        for row in reader:
            if len(row) != 4:
                continue  # Пропускаем некорректные строки

            name, region, date_str, value_str = row

            # Ищем записи о пенсиях в Забайкальском крае за 2018 год
            if ('Средняя пенсия' in name and
                    'Забайкальский' in region):
                try:
                    date = datetime.strptime(date_str, '%Y-%m-%d')
                    value = float(value_str)
                    pension_data.append((date, value))
                except ValueError:
                    continue  # Пропускаем строки с ошибками в данных

except FileNotFoundError:
    print(f"Ошибка: Файл '{filename}' не найден.")
except Exception as e:
    print(f"Ошибка при чтении файла: {e}")

# Проверяем, есть ли данные
if pension_data:
    # Фильтруем данные за 2018 год
    pension_2018 = [(date, value) for date, value in pension_data if date.year == 2018]

    if pension_2018:
        # Вычисляем среднее
        dates = [date for date, value in pension_2018]
        values = [value for date, value in pension_2018]
        average_pension = sum(values) / len(values)

        print(f"Данные о пенсиях в Забайкальском крае за 2018 год:")
        for date, value in pension_2018:
            print(f"  {date.strftime('%Y-%m-%d')}: {value}")
        print(f"\nСредняя пенсия за 2018 год: {average_pension:.2f}")

        # Строим график
        plt.figure(figsize=(10, 5))
        plt.plot(dates, values, marker='o', linestyle='-', linewidth=2, markersize=8)
        plt.title('Изменение средней пенсии в Забайкальском крае за 2018 год')
        plt.xlabel('Дата')
        plt.ylabel('Средняя пенсия, руб.')
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    else:
        print("В данных нет записей о пенсиях в Забайкальском крае за 2018 год.")
else:
    print("В данных нет записей о пенсиях в Забайкальском крае.")

# Для проверки: выведем все найденные записи о пенсиях в файле
