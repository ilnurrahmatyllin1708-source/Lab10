"""Задание 3, вариант 1. Анализ продаж из CSV-файла."""

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
REQUIRED = ("Товар", "Цена", "Количество")


def read_sales(path: Path) -> tuple[dict[str, dict[str, float]], int, int]:
    """Читает CSV и агрегирует выручку и количество по товарам."""
    products: dict[str, dict[str, float]] = {}
    skipped = 0
    records = 0

    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            raise ValueError("файл пуст или не содержит заголовка")
        for column in REQUIRED:
            if column not in reader.fieldnames:
                raise ValueError(f"нет обязательной колонки: {column}")

        for row in reader:
            name = (row.get("Товар") or "").strip()
            try:
                price = float((row.get("Цена") or "").strip())
                quantity = int((row.get("Количество") or "").strip())
            except ValueError:
                skipped += 1
                continue

            if not name or not math.isfinite(price) or price <= 0 or quantity <= 0:
                skipped += 1
                continue

            if name not in products:
                products[name] = {"revenue": 0.0, "quantity": 0.0}
            products[name]["revenue"] += price * quantity
            products[name]["quantity"] += quantity
            records += 1

    return products, skipped, records


def write_report(path: Path, lines: list[str]) -> None:
    """Сохраняет текстовый отчёт по продажам."""
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        for line in lines:
            file.write(f"{line}\n")


def main() -> None:
    """Считает общую выручку и самый продаваемый товар."""
    source = DATA / "sales.csv"
    destination = DATA / "sales_report.txt"

    try:
        products, skipped, records = read_sales(source)
    except (OSError, ValueError) as error:
        print(f"Ошибка чтения CSV: {error}")
        return

    if not products:
        print("В файле нет корректных продаж")
        return

    total_revenue = sum(item["revenue"] for item in products.values())
    best_seller = max(
        products.items(),
        key=lambda item: (item[1]["quantity"], item[0]),
    )
    revenue_leader = max(
        products.items(),
        key=lambda item: (item[1]["revenue"], item[0]),
    )

    report = [
        "ОТЧЁТ ПО ПРОДАЖАМ",
        f"Файл: {source.relative_to(ROOT).as_posix()}",
        f"Корректных записей: {records}",
        f"Пропущено строк: {skipped}",
        f"Товаров: {len(products)}",
        "",
        "Выручка по товарам:",
    ]
    for name in sorted(products):
        item = products[name]
        quantity = int(item["quantity"])
        report.append(f"  {name} — {item['revenue']:.2f} ({quantity} шт.)")
    report.extend(
        [
            "",
            f"Общая выручка: {total_revenue:.2f}",
            f"Самый продаваемый товар: {best_seller[0]} "
            f"({int(best_seller[1]['quantity'])} шт.)",
            f"Лидер по выручке: {revenue_leader[0]} "
            f"({revenue_leader[1]['revenue']:.2f})",
        ]
    )

    try:
        write_report(destination, report)
    except OSError as error:
        print(f"Ошибка записи отчёта: {error}")
        return

    print("=== Задание 3 (вариант 1). Анализ продаж ===")
    for line in report[1:]:
        print(line)
    print(f"Сохранено: {destination.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
