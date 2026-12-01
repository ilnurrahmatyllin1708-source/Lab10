"""СР 2. Случайные числа: создание файла, сумма и среднее."""

import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def generate_numbers(path: Path, count: int = 20, seed: int = 2026) -> list[int]:
    """Создаёт файл со случайными числами от 1 до 100."""
    generator = random.Random(seed)
    numbers = [generator.randint(1, 100) for _ in range(count)]
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        for number in numbers:
            file.write(f"{number}\n")
    return numbers


def read_numbers(path: Path) -> tuple[list[float], int]:
    """Читает числа по одному на строку."""
    numbers: list[float] = []
    skipped = 0
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            text = line.strip()
            if not text:
                continue
            try:
                numbers.append(float(text))
            except ValueError:
                skipped += 1
    return numbers, skipped


def main() -> None:
    """Генерирует числа, считает статистику и пишет результат."""
    source = DATA / "numbers_random.txt"
    destination = DATA / "result_random.txt"

    try:
        generated = generate_numbers(source)
        numbers, skipped = read_numbers(source)
    except OSError as error:
        print(f"Ошибка ввода-вывода: {error}")
        return

    total = sum(numbers)
    average = total / len(numbers)
    result = [
        f"Файл: {source.relative_to(ROOT).as_posix()}",
        f"Сгенерировано чисел: {len(generated)} (seed=2026)",
        f"Корректных чисел: {len(numbers)}",
        f"Пропущено строк: {skipped}",
        f"Сумма: {int(total)}",
        f"Среднее: {average:.2f}",
        f"Максимум: {int(max(numbers))}",
        f"Минимум: {int(min(numbers))}",
    ]

    try:
        with open(destination, "w", encoding="utf-8", newline="\n") as file:
            for line in result:
                file.write(f"{line}\n")
    except OSError as error:
        print(f"Ошибка записи результата: {error}")
        return

    print("=== СР 2. Случайные числа: сумма и среднее ===")
    for line in result:
        print(line)
    print(f"Сохранено: {destination.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
