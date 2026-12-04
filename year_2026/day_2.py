STEPS = [
"r",
"o",
"y",
"g",
"b",
"v",
]

def calculate_distance(instructions: list) -> int:
    distance = 0
    for tgt in instructions:
        advance = (STEPS.index(tgt) - distance % 6) % 6
        advance = 6 if advance == 0 else advance
        distance += advance
    return distance

def part_1(data: list[str]) -> int:
    return calculate_distance(list(data[0]))


def part_2(data: list[str]) -> int:
    # we need to rearrange the instruction set such that the next movement is always the farthest away from this one
    optimal_ordering = [STEPS[-i] for i in range(len(STEPS))]

    formatted_data = list(data[0])
    formatted_data.sort(key=lambda x: optimal_ordering.index(x))

    return calculate_distance(formatted_data)


def solve(data) -> tuple[int, int]:
    return part_1(data), part_2(data)
