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
        for j in range(rows):
            # skip if there is no tree
            if data[i][j] != "#":
                continue
            # get maximum edge length of forest
            max_edge_len = min(lines-i, rows-j)
            for e in range(1, max_edge_len):
                # account for rotations
                max_rot = min(lines-i-e-1, j)
                for r in range(max_rot+1):
                    tl = (i ,j)
                    tr = (i + r, j + e)
                    br = (i + e + r, j + e - r)
                    bl = (i + e, j - r)

                    # check the corners accounting for rotation
                    if (
                        data[tl[0]][tl[1]]
                        == data[tr[0]][tr[1]]
                        == data[br[0]][br[1]]
                        == data[bl[0]][bl[1]]
                        == "#"
                    ):
                        nb_forests += 1

    return nb_forests

