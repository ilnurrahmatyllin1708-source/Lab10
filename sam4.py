"""СР 4. Скрипт-фильтр лог-файла: только строки с ERROR."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
ERROR_PATTERN = re.compile(r"\bERROR\b")


def main() -> None:
    """Записывает строки с ERROR в отдельный файл."""
    source = DATA / "app.log"
    destination = DATA / "errors_only.log"

    try:
        with open(source, "r", encoding="utf-8") as file:
            lines = [line.rstrip("\r\n") for line in file]
    except OSError as error:
        print(f"Ошибка чтения лога: {error}")
        return

    errors = [line for line in lines if ERROR_PATTERN.search(line)]

    try:
        with open(destination, "w", encoding="utf-8", newline="\n") as file:
            for line in errors:
                file.write(f"{line}\n")
    except OSError as error:
        print(f"Ошибка записи файла: {error}")
        return

    print("=== СР 4. Скрипт-фильтр лог-файла ===")
    print(f"Файл: {source.relative_to(ROOT).as_posix()}")
    print(f"Всего строк: {len(lines)}")
    print(f"Строк с ERROR: {len(errors)}")
    print(f"Сохранено: {destination.relative_to(ROOT).as_posix()}")
    print("В новом файле только строки уровня ERROR.")


if __name__ == "__main__":
    main()
