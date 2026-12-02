import importlib
from pathlib import Path
from collections.abc import Callable
from utils import downloader


def get_day_and_part() -> tuple[int, int]:
    while True:
        try:
            day = int(input("Choose day (1-12):"))
            if 1 <= day <= 12:
                break
            print("Invalid day. Choose a number between 1 and 12.")
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            part = int(input("Choose part (1-2):"))
            if part in (1, 2):
                break
            print("Invalid part. Choose 1 or 2.")
        except ValueError:
            print("Please enter a valid number.")

    return day, part


def day_exists(day: int) -> bool:
    day_path = Path(__file__).parent / f"Day{day:02d}"
    return day_path.is_dir()


def input_exists(day: int) -> bool:
    input_path = Path(__file__).parent / f"Day{day:02d}" / "input.txt"
    return input_path.is_file()


def get_data(day: int) -> str:
    file_path = Path(__file__).parent / f"Day{day:02d}" / "input.txt"
    return file_path.read_text()


def get_user_decision(question: str) -> bool:
    while True:
        decision = input(question).strip().lower()

        if decision == "y":
            return True
        elif decision == "n":
            return False

        print("Invalid input. Please enter 'y' or 'n'.")


def get_solution(day: int, part: int) -> Callable[[str], int]:
    module_name = f"Day{day:02d}.solution{part}"
    module = importlib.import_module(module_name)
    return module.solve


def main() -> None:
    day, part = get_day_and_part()
    if not day_exists(day):
        print(f"Day {day:02d} hasn't been created yet.")
        return
    if input_exists(day):
        if get_user_decision("Input file already exists. Download it again? (y/n):"):
            input_data = downloader.download_data(day)
            downloader.save_data(day, input_data)
        else:
            input_data = get_data(day)

    else:
        if get_user_decision("Input file not found. Download it to continue? (y/n):"):
            input_data = downloader.download_data(day)
            downloader.save_data(day, input_data)
        else:
            print("Cannot continue without data")
            return

    solution = get_solution(day, part)
    result = solution(input_data)
    print("Result:", result)


if __name__ == "__main__":
    main()
