def safe_read(
    path: str, encoding: str = "utf-8"
) -> tuple[list[str] | None, Exception | None]:
    try:
        with open(path, "r", encoding=encoding) as file:
            data = file.read().splitlines()
        return data, None
    except (OSError, UnicodeDecodeError, TypeError, ValueError, MemoryError) as e:
        return [], e


def main(path: str = "report.txt"):
    data, error = safe_read(path)

    if error is None:
        print(data)
        return
    else:
        if isinstance(error, FileNotFoundError):
            print("Файла не существует или указана битая ссылка")
        elif isinstance(error, PermissionError):
            print("Недостаточно прав на чтение файла или родительской директории")
        elif isinstance(error, IsADirectoryError):
            print("Указан путь на директорию")
        elif isinstance(error, NotADirectoryError):
            print("Один из указанных компонентов пути является файлом")
        elif isinstance(error, UnicodeDecodeError):
            print("Ошибка расшифровки файла")
        elif isinstance(error, MemoryError):
            print("Недостаточно памяти для открытия файла")
        elif isinstance(error, (ValueError, TypeError)):
            print("Переданы невалидные аргументы")
        else:
            print("Неизвестная ошибка")


if __name__ == "__main__":
    main()
    print()
    main("abc.txt")
