from functools import reduce
from operator import mul, add


def part_1(data: list[str]) -> int:
    homework: list[list[str]] = []
    total = 0
    for line in data:
        homework.append(line.split())
    # transpose data because cephalopods are funny
    homework = list(map(list, zip(*homework)))
    for problem in homework:
        if problem[-1] == "*":
            ans = reduce(mul, map(int, problem[:-1]))
        else:
            ans = sum(map(int, problem[:-1]))
        total += ans

    return total


def part_2(data: list[str]) -> int:
    homework: list[str] = []
    total = 0
    # transpose data first because cephalopods are extra funny this time
    transposed_data = list(map(list, zip(*data)))
    operands = [add if operand == "+" else mul for operand in data[-1].split()]
    print(data)
    print(transposed_data)
    # get rid of the individual chars, make them into strings
    for line in transposed_data:
        homework.append("".join(line))

    # time to solve
    running_total = 0
    operand = operands.pop()
    for i in range(len(homework)):
        if homework[i].strip() == "" or i == len(homework)-1:
            print(running_total)
            total += running_total
            running_total = 0
        elif homework[i][-1] == "+":
            operand = add
            running_total = int(homework[i][:-1])
        elif homework[i][-1] == "*":
            operand = mul
            running_total = int(homework[i][:-1])
        else:
            running_total = operand(int(homework[i]), running_total)

    print(homework)
    return total


def solve(data: list[str]) -> tuple[int,int]:
    return part_1(data), part_2(data)

if __name__ == "__main__":
    import sys
    sys.path.insert(1, "..")
    from utils import get_input_path

    with open(get_input_path(__file__), "r") as f:
        data = f.read().splitlines()
        solve(data)
