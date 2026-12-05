def part_1(data: list[str]) -> int:
    lines = len(data)
    rows = len(data[0])
    nb_forests = 0
    for i in range(lines):
        for j in range(rows):
            # skip if there is no tree
            if data[i][j] != "#":
                continue
            # get maximum edge length of forest
            max_edge_len = min(lines-i, rows-j)
            for edge_len in range(1, max_edge_len):

                # check the corners
                if data[i][j] == data[i][j+edge_len] == data[i+edge_len][j] == data[i+edge_len][j+edge_len] == "#":
                    nb_forests += 1

    return nb_forests

def part_2(data: list[str]) -> int:
    lines = len(data)
    rows = len(data[0])
    nb_forests = 0
    for i in range(lines):
        # get all trees in that line
        init_candidates = [index for index, x in enumerate(data[i]) if x=="#"]
        for j in range(rows):
            # get maximum edge length of forest
            max_edge_len = min(lines-i, rows-j)
            for edge_len in range(1, max_edge_len):
                # account for rotations
                for rotation_factor in range(edge_len):

                    # check the corners accounting for rotation
                    if (
                        data[i][j] 
                        == data[i+rotation_factor][j+edge_len-rotation_factor] 
                        == data[i+edge_len-rotation_factor][j+rotation_factor] 
                        == data[i+edge_len-rotation_factor][j+edge_len-rotation_factor] 
                        == "#"
                    ):
                        nb_forests += 1

    return nb_forests

