"""СР 7. Безопасное чтение файлов без падения программы."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def safe_read_lines(path: Path) -> tuple[list[str], bool]:
    """Читает файл и возвращает список строк и признак успеха."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            return [line.rstrip("\r\n") for line in file], True
    except FileNotFoundError:
        print(f"  Файл не найден: {path.name} — возвращён пустой список")
    except PermissionError:
        print(f"  Нет прав на чтение: {path.name} — возвращён пустой список")
    except OSError as error:
        print(f"  Ошибка чтения {path.name}: {error} — возвращён пустой список")
    return [], False


def check_file(path: Path, label: str) -> None:
    """Пробует прочитать файл и сообщает результат."""
    print(f"Чтение {label}:")
    lines, success = safe_read_lines(path)
    if success:
        print(f"  Успешно, строк: {len(lines)}")


def main() -> None:
    """Проверяет существующий, пустой и отсутствующий файлы."""
    print("=== СР 7. Безопасное чтение файлов ===")
    check_file(DATA / "app.log", "data/app.log")
    check_file(DATA / "empty.txt", "data/empty.txt")
    check_file(DATA / "missing.log", "data/missing.log")
    print("Программа завершилась без исключения.")


if __name__ == "__main__":
    main()
