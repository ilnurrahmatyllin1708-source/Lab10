"""СР 6. Менеджер задач (To-Do) с хранением в tasks.txt."""

import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
TASKS = DATA / "tasks.txt"


@dataclass
class Task:
    """Задача с признаком выполнения."""

    text: str
    done: bool = False

    def format_line(self) -> str:
        """Возвращает строку для сохранения в файле."""
        mark = "X" if self.done else " "
        return f"[{mark}] {self.text}"


def load_tasks(path: Path) -> list[Task]:
    """Загружает задачи, пропуская некорректные строки."""
    if not path.exists():
        return []

    tasks: list[Task] = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            text = line.strip()
            if len(text) < 5 or text[0] != "[" or text[2] != "]" or text[3] != " ":
                continue
            if text[1] not in {" ", "X", "x"}:
                continue
            body = text[4:].strip()
            if body:
                tasks.append(Task(body, text[1].upper() == "X"))
    return tasks


def save_tasks(path: Path, tasks: list[Task]) -> None:
    """Сохраняет задачи в формате [ ] / [X]."""
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        for task in tasks:
            file.write(f"{task.format_line()}\n")


def print_tasks(tasks: list[Task]) -> None:
    """Выводит нумерованный список задач."""
    if not tasks:
        print("  (список пуст)")
        return
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task.format_line()}")


def find_task(tasks: list[Task], value: str) -> Task | None:
    """Находит задачу по номеру в списке или по точному тексту."""
    value = value.strip().rstrip(".")
    if not value:
        return None
    if value.isdigit():
        number = int(value)
        if 1 <= number <= len(tasks):
            return tasks[number - 1]
        return None
    for task in tasks:
        if task.text == value:
            return task
    return None


def change_done(
    path: Path,
    tasks: list[Task],
    value: str,
    done: bool,
) -> None:
    """Ставит или снимает отметку выполнения."""
    value = value.strip()
    if not value or value.rstrip(".") == "0":
        print("Отменено")
        return

    task = find_task(tasks, value)
    if task is None:
        print("Задача не найдена")
        return
    if task.done == done:
        print("Задача уже выполнена" if done else "Задача ещё не выполнена")
        return

    task.done = done
    save_tasks(path, tasks)
    print("Задача отмечена выполненной" if done else "Отметка снята")


def run_demo(path: Path) -> None:
    """Демонстрационный сценарий для воспроизводимого вывода."""
    path.unlink(missing_ok=True)
    tasks: list[Task] = []

    print("=== СР 6. Менеджер задач (To-Do) ===")
    print(f"Файл: {path.relative_to(ROOT).as_posix()}")

    for text in ["Купить хлеб", "Позвонить в деканат", "Подготовить отчёт по ЛР10"]:
        tasks.append(Task(text))
        print(f"Добавлено: {text}")

    for task in tasks:
        if task.text == "Позвонить в деканат":
            task.done = True
            print("Отмечено выполненной: Позвонить в деканат")
            break

    save_tasks(path, tasks)
    print()
    print("Текущий список задач:")
    print_tasks(tasks)
    print(f"Выполнено: {sum(task.done for task in tasks)} из {len(tasks)}")


def run_interactive(path: Path) -> None:
    """Интерактивный режим управления задачами."""
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")

    tasks = load_tasks(path)
    print("=== Менеджер задач ===")
    while True:
        print(
            "1 — добавить, 2 — отметить, 3 — показать, " "4 — снять отметку, 0 — выход"
        )
        try:
            choice = input("Выбор: ").strip()
        except EOFError:
            break
        if choice == "0":
            break
        if choice == "1":
            text = input("Текст задачи: ").strip()
            if text:
                tasks.append(Task(text))
                save_tasks(path, tasks)
                print("Задача добавлена")
            else:
                print("Ошибка: текст задачи не может быть пустым")
        elif choice == "2":
            print_tasks(tasks)
            value = input("Номер или текст задачи (0 — отмена): ")
            change_done(path, tasks, value, True)
        elif choice == "3":
            print_tasks(tasks)
        elif choice == "4":
            print_tasks(tasks)
            value = input("Номер или текст задачи (0 — отмена): ")
            change_done(path, tasks, value, False)
        else:
            print("Неизвестная команда")


def main() -> None:
    """Запускает демонстрацию или интерактивный режим."""
    try:
        if "--demo" in sys.argv:
            run_demo(TASKS)
        else:
            run_interactive(TASKS)
    except OSError as error:
        print(f"Ошибка работы с файлом: {error}")


if __name__ == "__main__":
    main()
