import importlib
from pathlib import Path
from collections.abc import Callable

def get_day_and_part() -> tuple[int, int]:
    day = int(input("Choose day (1-12):"))
    part = int(input("Choose part (1-2):"))
    return day, part

def get_solution(day: int, part: int) -> Callable[[str], int]:
    module_name = f"Day{day:02d}.solution{part}"
    module = importlib.import_module(module_name)
    return module.solve

def get_data(day: int, part: int) -> str:
    relative_path = Path(__file__).parent / f"Day{day:02d}" / "input.txt"
    return relative_path.read_text()

def main() -> None:
    day, part = get_day_and_part()
    solution = get_solution(day, part)
    input_data = get_data(day, part)
    result = solution(input_data)
    print("Result", result)

if __name__ == "__main__":
    main()
