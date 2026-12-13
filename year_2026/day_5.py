from itertools import combinations
def part_1(data: list[str]) -> int:
    obtained = []
    buttons = data[0].split()

    combos = []

    for i in range(len(buttons)):
        combos.append([buttons[i]])
        for j in range(len(buttons)):
            combos.append([buttons[i], buttons[j]])
            for k in range(len(buttons)):
                combos.append([buttons[i], buttons[j], buttons[k]])


    for combo in combos:
        curr = 0
        for keypress in combo:
            curr = calculate(curr, keypress)
        obtained.append(curr)
    obtained = list(set(obtained))
    return sum(obtained)

def part_2(data: list[str]) -> int:

    return 0

def calculate(curr, keypress):
        keypress = keypress.strip("[]")
        if "*" in keypress: # multiply
            curr *= int(keypress[1:])
        elif "/" in keypress: # divide, floor
            curr = curr // int(keypress[1:])
        elif "->" in keypress: # replace left with right
            a, b = keypress.split("->")
            curr = int(str(curr).replace(a, b))
        elif "oct" in keypress: # octal
            curr = int(oct(curr)[2:])
        elif "bksp" in keypress: # remove rightmost
            curr = list(str(curr))[:-1]
            if len(curr) == 0:
                curr = 0
            else:
                curr = int("".join(curr))
        else: # append
            curr = str(curr) + keypress
            curr = int(curr)

        return curr

