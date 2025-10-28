import os
from typing import Tuple


def total_salary(path: str) -> Tuple[int, int]:
    total_sum = 0
    developer_count = 0
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) == 2:
                    try:
                        salary = int(parts[1])
                        total_sum += salary
                        developer_count += 1
                    except ValueError:
                        print(f"Помилка: Некоректний формат зарплати в рядку: '{line.strip()}'")
                        continue
                else:
                    print(f"Помилка: Некоректний формат рядка (не 2 поля): '{line.strip()}'")
                    continue
    except FileNotFoundError:
        print(f"Помилка: Файл не знайдено за шляхом: {path}")
        return (0, 0)
    except Exception as e:
        print(f"Виникла несподівана помилка: {e}")
        return (0, 0)
    if developer_count > 0:
        average_salary = total_sum // developer_count  
    else:
        print("Попередження: Файл порожній або не містить коректних даних про зарплату.")
        average_salary = 0

    return (total_sum, average_salary)

if __name__ == "__main__":
    # Визначаємо шлях до файлу відносно місця розташування цього скрипту
    script_dir = os.path.dirname(os.path.abspath(__file__))
    salary_path = os.path.join(script_dir, "salary_file.txt")
    total, average = total_salary(salary_path)
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
    