def solve(input_data: str) -> int:
    id_dict = {}
    for line in input_data.splitlines():
        if line.strip() in id_dict.keys():
            id_dict[line.strip()] += 1
        else:
            id_dict[line.strip()] = 1
    top_three = sorted(id_dict.items(), key=lambda item: item[1], reverse=True)[:3]
    top_three = [int(item[0]) for item in top_three]
    return top_three[0] * top_three[1] * top_three[2]
