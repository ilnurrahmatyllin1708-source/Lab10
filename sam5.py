"""СР 5. Расширенный анализ логов и отчёт report.txt."""

import re
from collections import Counter
from dataclasses import dataclass
from ipaddress import ip_address
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
LEVELS = ("ERROR", "INFO", "WARNING")
LOG_PATTERN = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) "
    r"(?P<time>\d{2}:\d{2}:\d{2}) "
    r"\[(?P<level>[A-Z]+)\] "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) - "
    r"(?P<message>.*)$"
)


@dataclass(frozen=True)
class LogEntry:
    """Одна корректная запись лога."""

    level: str
    ip: str
    message: str


def parse_log_line(line: str) -> LogEntry | None:
    """Разбирает строку лога и проверяет уровень и IP-адрес."""
    match = LOG_PATTERN.fullmatch(line.strip())
    if match is None:
        return None

    data = match.groupdict()
    if data["level"] not in LEVELS:
        return None

    try:
        address = ip_address(data["ip"])
    except ValueError:
        return None
    if address.version != 4:
        return None

    return LogEntry(
        level=data["level"],
        ip=str(address),
        message=data["message"],
    )


def read_log(path: Path) -> tuple[list[LogEntry], int]:
    """Читает корректные записи и считает пропущенные строки."""
    entries: list[LogEntry] = []
    skipped = 0
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            entry = parse_log_line(line)
            if entry is None:
                skipped += 1
            else:
                entries.append(entry)
    return entries, skipped


def format_report(
    source: Path,
    entries: list[LogEntry],
    skipped: int,
) -> list[str]:
    """Формирует строки отчёта по логу."""
    levels = Counter(entry.level for entry in entries)
    addresses = sorted({entry.ip for entry in entries})
    errors = Counter(entry.ip for entry in entries if entry.level == "ERROR")

    lines = [
        "ОТЧЁТ ПО АНАЛИЗУ ЛОГОВ",
        f"Файл: {source.relative_to(ROOT).as_posix()}",
        f"Всего корректных записей: {len(entries)}",
        f"ERROR: {levels.get('ERROR', 0)}",
        f"INFO: {levels.get('INFO', 0)}",
        f"WARNING: {levels.get('WARNING', 0)}",
        f"Уникальных IP: {len(addresses)}",
    ]
    lines.extend(f"  {address}" for address in addresses)
    if errors:
        worst_ip, worst_count = sorted(
            errors.items(),
            key=lambda item: (-item[1], item[0]),
        )[0]
        lines.append(f"Самый проблемный IP: {worst_ip} (ошибок: {worst_count})")
    else:
        lines.append("Самый проблемный IP: нет ошибок")
    lines.append(f"Пропущено некорректных строк: {skipped}")
    return lines


def main() -> None:
    """Считает статистику по логу и сохраняет отчёт."""
    source = DATA / "app.log"
    destination = DATA / "report.txt"

    try:
        entries, skipped = read_log(source)
    except OSError as error:
        print(f"Ошибка чтения лога: {error}")
        return

    report = format_report(source, entries, skipped)

    try:
        with open(destination, "w", encoding="utf-8", newline="\n") as file:
            for line in report:
                file.write(f"{line}\n")
    except OSError as error:
        print(f"Ошибка записи отчёта: {error}")
        return

    print("=== СР 5. Анализ логов ===")
    for line in report[1:]:
        print(line)
    print(f"Сохранено: {destination.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
