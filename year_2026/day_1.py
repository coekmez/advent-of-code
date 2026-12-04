import math

def get_sorted_counts(data: list[str]) -> dict:
    counts = {}
    # get counts
    for line in data:
        num = int(line)
        counts[num] = counts[num] + 1 if num in counts else 1

    # sort by occurrence
    return dict(sorted(counts.items(), key=lambda item: item[1]))

def part_1(data: list[str]) -> int:

    return math.prod(list(get_sorted_counts(data).keys())[-3:])

def part_2(data: list[str]) -> int:
    
    return math.prod(list(get_sorted_counts(data).keys())[:3])

def solve(data: list[str]) -> tuple[int, int]:
    return part_1(data), part_2(data)
