from ind4 import get_logs


def analyse_logs(logs: list) -> dict[str, int] | None:
    if logs is None:
        return None

    result = {
        "ERROR": 0,
        "WARNING": 0,
        "INFO": 0
    }

    for log in logs:
        if "ERROR" in log:
            result["ERROR"] += 1
        elif "WARNING" in log:
            result["WARNING"] += 1
        elif "INFO" in log:
            result["INFO"] += 1

    return result


def report_write(text: str, path: str = "report.txt") -> bool:
    try:
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
        return True
    except OSError:
        return False


def main():
    logs = get_logs()
    analysis = analyse_logs(logs)

    if analysis is None:
        print("Не удалось прочитать логи")
        return

    report = "\n".join([f"Кол-во {i}: {analysis[i]}" for i in analysis])
    print("Результат (записан в report.txt):")
    print(report)

    if report_write(report):
        print("Успешная запись")
        return
    print("Запись в файл не удалась")




if __name__ == '__main__':
    main()
