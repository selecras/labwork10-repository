def analyze_numbers(filename: str) -> dict:
    numbers = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    num = float(line.strip())
                    numbers.append(num)
                except ValueError:
                    print(f"Пропущено некорректное значение: {line.strip()}")
    except FileNotFoundError:
        return {"error": "Файл не найден"}

    if not numbers:
        return {"error": "Нет корректных чисел"}

    return {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers),
    }


print(analyze_numbers("numbers.txt"))
