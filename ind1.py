def add_note(text: str, filename: str = "notes.txt") -> None:
    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(text + "\n")
        print("Заметка добавлена")
    except FileNotFoundError:
        print("Файл не найден")
    except PermissionError:
        print("У вас недостаточно прав на запись в файл")
    except IsADirectoryError:
        print("Указан путь на директорию")
    except UnicodeEncodeError:
        print("Неподдерживаемые символы")


def read_notes(filename: str = "notes.txt") -> None:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = f.read()
        print(data)
    except FileNotFoundError:
        print("Файл не найден")
    except PermissionError:
        print("У вас недостаточно прав на чтение файла")
    except IsADirectoryError:
        print("Указан путь на директорию")
    except UnicodeDecodeError:
        print("Неподдерживаемые символы")


def delete_notes(filename: str = "notes.txt") -> None:
    try:
        with open(filename, "w", encoding="utf-8"):
            pass
        print("Содержимое заметок удалено")
    except FileNotFoundError:
        print("Файл не найден")
    except PermissionError:
        print("У вас недостаточно прав на запись в файл")
    except IsADirectoryError:
        print("Указан путь на директорию")


def main() -> None:
    print("=== ЗАМЕТКИ ===")
    print("1. Запись")
    print("2. Чтение")
    print("3. Удалить все заметки")
    print("0. Выход")
    while True:
        choice = input("Ваш выбор: ")
        match choice:
            case "1":
                add_note(input("Введите любой текст: "))
            case "2":
                read_notes()
            case "3":
                delete_notes()
            case "0":
                break
            case _:
                print("Некорректный выбор")


if __name__ == "__main__":
    main()
