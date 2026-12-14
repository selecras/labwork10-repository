import csv


def get_students(path: str = "students_grades.csv"):
    grades = []
    with open(path, "r", encoding="cp1251", newline="") as file:
        for row in list(csv.reader(file, delimiter=";"))[1:]:
            row[-1] = int(row[-1])
            grades.append(row)

    return grades


def student_analysis(grades):
    result = {}

    for name, _, grade in grades:
        result.setdefault(name, []).append(grade)

    for student in result:
        student_grades = result[student]
        result[student] = sum(student_grades) / len(student_grades)

    return result


def main():
    grades = get_students()
    analysis = student_analysis(grades)
    print("=== ЖУРНАЛ ===")
    for student in analysis:
        print(f"ФИО: {student}\nСредний балл: {analysis[student]:.2f}\n")


if __name__ == "__main__":
    main()
