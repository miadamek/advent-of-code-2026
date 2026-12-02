def solve(input_data: str) -> int:
    id_dict = {}
    for line in input_data.splitlines():
        if line.strip() in id_dict.keys():
            id_dict[line.strip()] += 1
        else:
            id_dict[line.strip()] = 1
    bottom_three = sorted(id_dict.items(), key=lambda item: item[1])[:3]
    bottom_three = [int(item[0]) for item in bottom_three]
    return bottom_three[0] * bottom_three[1] * bottom_three[2]
