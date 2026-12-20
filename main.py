"""Maze shortest-path solver: BFS from S to E for every maze in the file.

Input: mazes separated by one empty line, each a rectangle of '#', '.',
'S', 'E'. Output: one line per maze, the fewest 4-direction moves from
S to E, or -1 when unreachable. The grid is flattened to bytes and BFS
runs level by level over integer cell indices, so the inner loop is
plain arithmetic on a bytearray visited map.
"""
import os


def solve_maze(rows):
    r_count = len(rows)
    c_count = len(rows[0])
    flat = b"".join(rows)
    start = flat.index(83)  # 'S'
    goal = flat.index(69)   # 'E'
    if start == goal:
        return 0
    seen = bytearray(len(flat))
    seen[start] = 1
    frontier = [start]
    dist = 0
    last_row_start = len(flat) - c_count
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            col = cell % c_count
            # left
            if col:
                nb = cell - 1
                if not seen[nb] and flat[nb] != 35:
                    if nb == goal:
                        return dist
                    seen[nb] = 1
                    append(nb)
            # right
            if col != c_count - 1:
                nb = cell + 1
                if not seen[nb] and flat[nb] != 35:
                    if nb == goal:
                        return dist
                    seen[nb] = 1
                    append(nb)
            # up
            if cell >= c_count:
                nb = cell - c_count
                if not seen[nb] and flat[nb] != 35:
                    if nb == goal:
                        return dist
                    seen[nb] = 1
                    append(nb)
            # down
            if cell < last_row_start:
                nb = cell + c_count
                if not seen[nb] and flat[nb] != 35:
                    if nb == goal:
                        return dist
                    seen[nb] = 1
                    append(nb)
        frontier = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = []
    for block in data.rstrip(b"\n").split(b"\n\n"):
        if block:
            answers.append(str(solve_maze(block.split(b"\n"))))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
