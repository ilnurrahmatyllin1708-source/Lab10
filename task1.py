"""Задание 1. Чтение файла и фильтрация строк со словом ERROR."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
ERROR_PATTERN = re.compile(r"\bERROR\b")


def read_lines(path: Path) -> list[str]:
    """Читает текстовый файл в кодировке UTF-8."""
    with open(path, "r", encoding="utf-8") as file:
        return [line.rstrip("\r\n") for line in file]


def write_lines(path: Path, lines: list[str]) -> None:
    """Записывает строки в новый файл в кодировке UTF-8."""
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        for line in lines:
            file.write(f"{line}\n")


def main() -> None:
    """Читает лог, оставляет строки с ERROR и сохраняет результат."""
    source = DATA / "app.log"
    destination = DATA / "errors_filtered.txt"

    try:
        lines = read_lines(source)
    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        return

    errors = [line for line in lines if ERROR_PATTERN.search(line)]

    try:
        write_lines(destination, errors)
    except OSError as error:
        print(f"Ошибка записи файла: {error}")
        return

    print("=== Задание 1. Фильтрация строк со словом ERROR ===")
    print(f"Файл: {source.relative_to(ROOT).as_posix()}")
    print(f"Прочитано строк: {len(lines)}")
    print(f"Найдено строк с ERROR: {len(errors)}")
    print(f"Сохранено: {destination.relative_to(ROOT).as_posix()}")
    print()
    print("Найденные строки:")
    for number, line in enumerate(errors, start=1):
        print(f"{number:2}. {line}")


if __name__ == "__main__":
    main()
