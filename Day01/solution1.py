from pathlib import Path

def submit_relative_path() -> Path:
    return Path(__file__).parent / input("Submit relative path to file:")

def find_three_most_common_ids(text_relative_path: str) -> list[int]:
    id_dict = {}
    with open(text_relative_path, 'r') as file:
        for line in file:
            if line.strip() in id_dict.keys():
                id_dict[line.strip()] += 1
            else:
                id_dict[line.strip()] = 1
    top_three = sorted(id_dict.items(), key=lambda item: item[1], reverse=True)[:3]
    top_three = [int(item[0]) for item in top_three]
    return top_three

def multiply_three_most_common(three_most_common: list[int]) -> int:
    return three_most_common[0] * three_most_common[1] * three_most_common[2]

def main() -> None:
    relative_path = submit_relative_path()
    three_most_common_ids = find_three_most_common_ids(relative_path)
    result = multiply_three_most_common(three_most_common_ids)
    print("Result", result)

main()
