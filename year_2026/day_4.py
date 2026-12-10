def part_1(data: list[str]) -> int:
    total_instructions = 0
    for line in data:
        # try inst lengths one by one
        unique_letters = set(line)
        unique_letters.discard("?")

        min_inst_len = len(unique_letters)
        max_inst_len = len(line)

        for inst_len in range(max(min_inst_len,1),max_inst_len+1):
            inst_len_found = True
            #print(f"Trying length {inst_len}")
            # track what we placed so far
            draft = list(line)
            # iterate through letters for the candidate instruction length. does it hold for all?
            for i in range(len(draft)-inst_len):
                # check all indices which have the same modulo
                next_i = i + inst_len

                # wildcard. nothing to do
                if draft[i] == "?":
                    continue
                # found a letter
                else:
                    if draft[next_i] == "?":
                        draft[next_i] = draft[i]
                    elif draft[i] == draft[next_i]:
                        continue
                    else:
                        inst_len_found = False
                        break
            if inst_len_found:
                total_instructions += inst_len

                break

    return total_instructions

def part_2(data: list[str]) -> int:
    giant_barcode = ["".join(data)]
    return part_1(giant_barcode)
