import os

def get_cats_info(path):
    cats_info = [] 
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                stripped_line = line.strip()
                if not stripped_line:
                    continue
                try:
                    parts = stripped_line.split(',')
                    if len(parts) == 3:
                        cat_id, name, age = parts
                        cat_dict = {
                            "id": cat_id.strip(),
                            "name": name.strip(),
                            "age": age.strip()
                        }
                        cats_info.append(cat_dict)
                    else:
                        print(f"Попередження: Рядок '{stripped_line}' пропущено. Некоректна кількість полів.")

                except ValueError as e:
                    print(f"Помилка обробки рядка '{stripped_line}': {e}")
                    continue
                    
    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return [] 
    except IOError as e:
        print(f"Помилка вводу/виводу: {e}")
        return [] 
    return cats_info


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    cats_path = os.path.join(script_dir, "cats_file.txt")
    cats_info = get_cats_info(cats_path)
    print(cats_info)