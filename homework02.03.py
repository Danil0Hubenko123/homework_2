import sys
from pathlib import Path
from colorama import init, Fore, Style

# Ініціалізація colorama (щоб працювало у Windows)
init(autoreset=True)

def print_dir_structure(directory: Path, prefix: str = ""):
    """
    Рекурсивно виводить структуру директорії з кольоровим форматуванням.
    Папки виділяються синім кольором, файли — зеленим.
    """

    # Отримуємо всі елементи директорії
    entries = list(directory.iterdir())
    entries_count = len(entries)

    for index, item in enumerate(entries):
        connector = "┗── " if index == entries_count - 1 else "┣── "

        if item.is_dir():
            print(f"{prefix}{Fore.BLUE}{connector} {item.name}{Style.RESET_ALL}")
            new_prefix = prefix + ("    " if index == entries_count - 1 else "┃   ")
            print_dir_structure(item, new_prefix)
        else:
            print(f"{prefix}{Fore.GREEN}{connector} {item.name}{Style.RESET_ALL}")


def main():
    """Основна функція для запуску скрипта."""
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Помилка: потрібно вказати шлях до директорії!{Style.RESET_ALL}")
        print("Приклад: python hw03.py /шлях/до/директорії")
        sys.exit(1)

    # Отримуємо шлях із аргументу
    path = Path(sys.argv[1])

    # Перевірка існування шляху
    if not path.exists():
        print(f"{Fore.RED}Помилка: шлях '{path}' не існує!{Style.RESET_ALL}")
        sys.exit(1)

    # Перевірка, що це директорія
    if not path.is_dir():
        print(f"{Fore.RED}Помилка: '{path}' не є директорією!{Style.RESET_ALL}")
        sys.exit(1)

    # Виведення кореневої директорії
    print(f"{Fore.YELLOW} {path.name}{Style.RESET_ALL}")
    print_dir_structure(path)


if __name__ == "__main__":
    main()
