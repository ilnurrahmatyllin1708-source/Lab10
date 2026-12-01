"""СР 1. Заметки: добавление в файл и чтение всех записей."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
NOTES = DATA / "notes.txt"


def read_new_notes() -> list[str]:
    """Запрашивает строки у пользователя до пустой строки."""
    notes: list[str] = []
    print("Введите заметки (пустая строка — завершение):")
    while True:
        try:
            line = input()
        except EOFError:
            break
        text = line.strip()
        if not text:
            break
        notes.append(text)
        print(f"Добавлено: {text}")
    return notes


def main() -> None:
    """Добавляет заметки в режиме 'a' и выводит весь файл."""
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")

    print("=== СР 1. Заметки: добавление и чтение ===")
    print(f"Файл: {NOTES.relative_to(ROOT).as_posix()}")

    notes = read_new_notes()
    try:
        NOTES.parent.mkdir(parents=True, exist_ok=True)
        NOTES.touch(exist_ok=True)
        with open(NOTES, "a", encoding="utf-8", newline="\n") as file:
            for note in notes:
                file.write(f"{note}\n")
    except OSError as error:
        print(f"Ошибка записи заметок: {error}")
        return

    print(f"Новых заметок: {len(notes)}")

    try:
        with open(NOTES, "r", encoding="utf-8") as file:
            all_notes = [line.rstrip("\r\n") for line in file]
    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        return

    print()
    print("Все записи в файле:")
    if not all_notes:
        print("  (файл пуст)")
    for number, note in enumerate(all_notes, start=1):
        print(f"{number}. {note}")


if __name__ == "__main__":
    main()
