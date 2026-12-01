"""Задание 2. Статистика по файлу чисел."""

import math
from pathlib import PathD

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def format_number(value: float) -> str:
    """Выводит целые числа без дробной части."""
    if value.is_integer():
        return str(int(value))
    return f"{value:g}"


def read_numbers(path: Path) -> tuple[list[float], int]:
    """Читает числа по одному на строку, пропуская пустые строки."""
    numbers: list[float] = []
    skipped = 0
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            text = line.strip()
            if not text:
                continue
            try:
                value = float(text)
            except ValueError:
                skipped += 1
                continue
            if not math.isfinite(value):
                skipped += 1
                continue
            numbers.append(value)
    return numbers, skipped


def write_result(path: Path, lines: list[str]) -> None:
    """Записывает строки отчёта в файл."""
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        for line in lines:
            file.write(f"{line}\n")


def main() -> None:
    """Считает сумму, среднее, минимум и максимум чисел."""
    source = DATA / "numbers.txt"
    destination = DATA / "result.txt"

    try:
        numbers, skipped = read_numbers(source)
    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        return

    if not numbers:
        print("В файле нет корректных чисел")
        return

    total = sum(numbers)
    average = total / len(numbers)
    minimum = min(numbers)
    maximum = max(numbers)

    result = [
        f"Файл: {source.relative_to(ROOT).as_posix()}",
        f"Корректных чисел: {len(numbers)}",
        f"Пропущено строк: {skipped}",
        f"Сумма: {format_number(total)}",
        f"Среднее: {average:.2f}",
        f"Максимум: {format_number(maximum)}",
        f"Минимум: {format_number(minimum)}",
    ]

    try:
        write_result(destination, result)
    except OSError as error:
        print(f"Ошибка записи файла: {error}")
        return

    print("=== Задание 2. Статистика по файлу чисел ===")
    for line in result:
        print(line)
    print(f"Сохранено: {destination.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
