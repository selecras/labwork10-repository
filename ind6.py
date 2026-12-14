PATH = "tasks.txt"


def get_tasks(filename: str = PATH) -> list[str]:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []


def save_tasks(tasks: list[str], filename: str = PATH) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.writelines(task + "\n" for task in tasks)


def add_task(tasks: list[str], text: str) -> None:
    if not text.strip():
        raise ValueError("Задача не может быть пустой")

    tasks.append(f"[ ] {text.strip()}")


def complete_task(tasks: list[str], task_id: int) -> None:
    if not 1 <= task_id <= len(tasks):
        raise IndexError("Задача не найдена")

    tasks[task_id - 1] = tasks[task_id - 1].replace("[ ]", "[X]", 1)


def show_tasks(tasks: list[str]) -> None:
    if not tasks:
        print("Список задач пуст")
        return

    for task_id, task in enumerate(tasks, 1):
        print(f"{task_id}. {task}")


def main() -> None:
    try:
        tasks = get_tasks()
    except (OSError, UnicodeError) as error:
        print(f"Ошибка чтения файла: {error}")
        return

    print("=== МЕНЕДЖЕР ЗАДАЧ ===")
    print("1. Просмотреть задачи")
    print("2. Добавить задачу")
    print("3. Отметить задачу выполненной")
    print("0. Выход")

    while True:
        choice = input("Ваш выбор: ")

        try:
            match choice:
                case "1":
                    show_tasks(tasks)

                case "2":
                    add_task(tasks, input("Введите задачу: "))
                    save_tasks(tasks)
                    print("Задача добавлена")

                case "3":
                    show_tasks(tasks)
                    task_id = int(input("Введите номер задачи: "))
                    complete_task(tasks, task_id)
                    save_tasks(tasks)
                    print("Задача выполнена")

                case "0":
                    break

                case _:
                    print("Некорректный выбор")

        except (ValueError, IndexError) as error:
            print(f"Ошибка: {error}")
        except (OSError, UnicodeError) as error:
            print(f"Не удалось сохранить задачи: {error}")

        print()


if __name__ == "__main__":
    main()
    