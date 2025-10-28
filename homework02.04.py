contacts = {}

def parse_input(user_input: str) -> tuple[str, list[str]]:
    try:
        cmd, *args = user_input.split()
        cmd = cmd.strip().lower()
        return cmd, args
    except ValueError:
        return "", []

# -----------------------------------------------------------------
""" ФУНКЦІЇ-ОБРОБНИКИ КОМАНД (Handlers) """
# -----------------------------------------------------------------

def add_contact(args: list[str]) -> str:
    if len(args) != 2:
        return "Некоректний формат. Використовуйте: add [ім'я] [номер телефону]"    
    name, phone = args
    contacts[name.capitalize()] = phone # Зберігаємо ім'я з великої літери для кращого виводу
    return "Contact added."

def change_contact(args: list[str]) -> str:
    if len(args) != 2:
        return "Некоректний формат. Використовуйте: change [ім'я] [новий номер телефону]"   
    name, new_phone = args
    capitalized_name = name.capitalize()    
    if capitalized_name not in contacts:
        return f"Помилка: Контакт '{capitalized_name}' не знайдено."    
    contacts[capitalized_name] = new_phone
    return "Contact updated."

def show_phone(args: list[str]) -> str:    
    if len(args) != 1:
        return "Некоректний формат. Використовуйте: phone [ім'я]"    
    name = args[0].capitalize()    
    if name not in contacts:
        return f"Помилка: Контакт '{name}' не знайдено."    
    return contacts[name]

def show_all() -> str:
    if not contacts:
        return "Контакти відсутні."
    result = "Усі контакти:\n"
    max_name_len = max(len(name) for name in contacts.keys()) 
    sorted_contacts = sorted(contacts.items())
    for name, phone in sorted_contacts:
        result += f"{name:<{max_name_len}} : {phone}\n"
    return result.strip()


# -----------------------------------------------------------------
""" ОСНОВНИЙ ЦИКЛ БОТА """
# -----------------------------------------------------------------

def main():
    print("Welcome to the assistant bot! ") 
    while True:
        user_input = input("Enter a command: ").strip()
        command, args = parse_input(user_input)
        if command in ["close", "exit"]:
            print("Good bye! 👋")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args))
        elif command == "change":
            print(change_contact(args))
        elif command == "phone":
            print(show_phone(args))
        elif command == "all":
            print(show_all())
        else:
            print("Invalid command. ")

if __name__ == "__main__":
    main()
    
    
    