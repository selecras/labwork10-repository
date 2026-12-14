def get_logs(path: str = "app.log") -> list[str] | None:
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = file.read().splitlines()
    except OSError:
        return None

    return data


def analyse_logs(logs: list, keyword: str = "ERROR") -> list[str] | None:
    if logs is None:
        return None

    result = [log for log in logs if keyword in log]
    return result


def main() -> None:
    logs = get_logs()
    analysis = analyse_logs(logs)

    if analysis is None:
        print("Не удалось прочитать логи")
        return

    for i in analysis:
        print(i)


if __name__ == "__main__":
    main()
