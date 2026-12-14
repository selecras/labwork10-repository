def get_students(path: str = "grades.txt") -> dict[int, dict[str, int]]:
    with open(path, "r", encoding="utf-8") as file:
        data = file.read().strip().splitlines()

    students = dict()
    for stud_id, student in enumerate(data, 1):
        name, grade = student.split(",")
        grade = int(grade)
        students[stud_id] = dict(name=name, grade=grade)

    return students


def main():
    students = tuple(get_students().values())
    avg = sum(student["grade"] for student in students) / len(students)
    a_students = len([student for student in students if student["grade"] == 5])
    print(f"Средний балл класса: {avg:.2f}")
    print(f"Количество отличников: {a_students}")


if __name__ == "__main__":
    main()
