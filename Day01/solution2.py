from pathlib import Path

def submit_relative_path() -> Path:
    return Path(__file__).parent / input("Submit relative path to file:")

def find_three_least_common_ids(text_relative_path: str) -> list[int]:
    id_dict = {}
    with open(text_relative_path, 'r') as file:
        for line in file:
            if line.strip() in id_dict.keys():
                id_dict[line.strip()] += 1
            else:
                id_dict[line.strip()] = 1
    top_three = sorted(id_dict.items(), key=lambda item: item[1])[:3]
    top_three = [int(item[0]) for item in top_three]
    return top_three

def multiply_three_least_common(three_least_common: list[int]) -> int:
    return three_least_common[0] * three_least_common[1] * three_least_common[2]

def main() -> None:
    relative_path = submit_relative_path()
    three_least_common_ids = find_three_least_common_ids(relative_path)
    result = multiply_three_least_common(three_least_common_ids)
    print("Result", result)

main()
