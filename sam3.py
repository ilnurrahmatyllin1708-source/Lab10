"""СР 3. Средний балл каждого студента из CSV-файла."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def read_grades(path: Path) -> tuple[list[tuple[str, int]], int]:
    """Читает корректные оценки из CSV-файла."""
    grades: list[tuple[str, int]] = []
    skipped = 0

    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            raise ValueError("файл пуст или не содержит заголовка")
        for column in ("ФИО", "Предмет", "Оценка"):
            if column not in reader.fieldnames:
                raise ValueError(f"нет обязательной колонки: {column}")

        for row in reader:
            name = (row.get("ФИО") or "").strip()
            subject = (row.get("Предмет") or "").strip()
            try:
                grade = int((row.get("Оценка") or "").strip())
            except ValueError:
                skipped += 1
                continue
            if not name or not subject or not 2 <= grade <= 5:
                skipped += 1
                continue
            grades.append((name, grade))

    return grades, skipped


def main() -> None:
    """Считает и выводит средний балл каждого студента."""
    source = DATA / "grades.csv"
    destination = DATA / "student_averages.txt"

    try:
        grades, skipped = read_grades(source)
    except (OSError, ValueError) as error:
        print(f"Ошибка чтения CSV: {error}")
        return

    if not grades:
        print("В файле нет корректных оценок")
        return

    sums: dict[str, int] = {}
    counts: dict[str, int] = {}
    for name, grade in grades:
        sums[name] = sums.get(name, 0) + grade
        counts[name] = counts.get(name, 0) + 1

    report = [
        "СРЕДНИЙ БАЛЛ ПО СТУДЕНТАМ",
        f"Файл: {source.relative_to(ROOT).as_posix()}",
        f"Корректных записей: {len(grades)}",
        f"Пропущено строк: {skipped}",
        f"Студентов: {len(sums)}",
    ]
    for name in sorted(sums):
        average = sums[name] / counts[name]
        report.append(f"  {name} — {average:.2f} (оценок: {counts[name]})")

    try:
        with open(destination, "w", encoding="utf-8", newline="\n") as file:
            for line in report:
                file.write(f"{line}\n")
    except OSError as error:
        print(f"Ошибка записи результата: {error}")
        return

    print("=== СР 3. Средний балл каждого студента ===")
    for line in report[1:]:
        print(line)
    print(f"Сохранено: {destination.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
