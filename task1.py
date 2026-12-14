def filter_errors(filename: str) -> None:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, 1):
                if "ERROR" in line:
                    print(f"Строка {line_num}: {line.strip()}")
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")


# Использование
filter_errors("app.log")
