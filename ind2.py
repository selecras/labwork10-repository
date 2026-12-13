from random import randint


# создание файла со случайными числами
def create_numbers() -> None:
    to_write = "\n".join(str(randint(-100, 100)) for _ in range(30))
    with open("ind2_numbers.txt", "w", encoding="utf-8") as file:
        file.write(to_write)


def main() -> str:
    create_numbers()
    with open("ind2_numbers.txt", "r", encoding="utf-8") as file:
        data = file.read().strip().splitlines()

    nums = [int(i) for i in data]
    summ = sum(nums)
    avg = summ / len(nums)

    result = f"Сумма чисел: {summ}\nСреднее арифметическое: {avg:.2f}"

    with open("result.txt", "w", encoding="utf-8") as file:
        file.write(result)

    return result


if __name__ == "__main__":
    print(main())
