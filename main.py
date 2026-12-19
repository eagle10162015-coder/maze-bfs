import os
import sys


def solve_maze(grid, width, start, goal):
    """Bidirectional BFS over a flat, wall-padded grid. Returns move count or -1.

    grid: bytearray of the maze, one '#' border ring already added, stride = width.
    start/goal: flat indices of 'S' and 'E' in the padded grid.
    """
    if start == goal:
        return 0
    n = len(grid)
    wall = 35  # ord('#')
    dist_s = [-1] * n
    dist_e = [-1] * n
    dist_s[start] = 0
    dist_e[goal] = 0
    front_s = [start]
    front_e = [goal]
    level_s = 0
    level_e = 0
    best = -1
    up = width
    down = width
    while front_s and front_e:
        # Expand whichever frontier is smaller; this keeps the explored area minimal.
        if len(front_s) <= len(front_e):
            nxt = []
            level_s += 1
            append = nxt.append
            for x in front_s:
                y = x - up
                if dist_s[y] < 0 and grid[y] != wall:
                    dist_s[y] = level_s
                    append(y)
                    de = dist_e[y]
                    if de >= 0:
                        c = level_s + de
                        if best < 0 or c < best:
                            best = c
                y = x + down
                if dist_s[y] < 0 and grid[y] != wall:
                    dist_s[y] = level_s
                    append(y)
                    de = dist_e[y]
                    if de >= 0:
                        c = level_s + de
                        if best < 0 or c < best:
                            best = c
                y = x - 1
                if dist_s[y] < 0 and grid[y] != wall:
                    dist_s[y] = level_s
                    append(y)
                    de = dist_e[y]
                    if de >= 0:
                        c = level_s + de
                        if best < 0 or c < best:
                            best = c
                y = x + 1
                if dist_s[y] < 0 and grid[y] != wall:
                    dist_s[y] = level_s
                    append(y)
                    de = dist_e[y]
                    if de >= 0:
                        c = level_s + de
                        if best < 0 or c < best:
                            best = c
            front_s = nxt
        else:
            nxt = []
            level_e += 1
            append = nxt.append
            for x in front_e:
                y = x - up
                if dist_e[y] < 0 and grid[y] != wall:
                    dist_e[y] = level_e
                    append(y)
                    ds = dist_s[y]
                    if ds >= 0:
                        c = level_e + ds
                        if best < 0 or c < best:
                            best = c
                y = x + down
                if dist_e[y] < 0 and grid[y] != wall:
                    dist_e[y] = level_e
                    append(y)
                    ds = dist_s[y]
                    if ds >= 0:
                        c = level_e + ds
                        if best < 0 or c < best:
                            best = c
                y = x - 1
                if dist_e[y] < 0 and grid[y] != wall:
                    dist_e[y] = level_e
                    append(y)
                    ds = dist_s[y]
                    if ds >= 0:
                        c = level_e + ds
                        if best < 0 or c < best:
                            best = c
                y = x + 1
                if dist_e[y] < 0 and grid[y] != wall:
                    dist_e[y] = level_e
                    append(y)
                    ds = dist_s[y]
                    if ds >= 0:
                        c = level_e + ds
                        if best < 0 or c < best:
                            best = c
            front_e = nxt
        # Stop once no future meeting can beat the best found: any new meeting cell
        # reached by expanding a side one more level has sum >= min(level_s, level_e)+1.
        if best >= 0 and best <= (level_s if level_s < level_e else level_e) + 1:
            break
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    # The grader mounts exactly one case file, <id>.in, in the input directory.
    in_name = None
    for name in os.listdir(in_dir):
        if os.path.isfile(os.path.join(in_dir, name)):
            in_name = name
            break
    if in_name is None:
        sys.exit(1)

    with open(os.path.join(in_dir, in_name), "rb") as fh:
        data = fh.read()

    if in_name.endswith(".in"):
        stem = in_name[:-3]
    else:
        stem = in_name
    out_name = stem + ".out"

    answers = []
    # Mazes are separated by exactly one blank line; split on the double newline.
    for block in data.split(b"\n\n"):
        if not block:
            continue
        # Width is the length of the first row; total cells give the height.
        nl = block.find(b"\n")
        if nl < 0:
            width = len(block)
        else:
            width = nl
        flat = block.replace(b"\n", b"")
        height = len(flat) // width
        # Add a one-cell wall border so no boundary checks are needed in the search.
        pad = width + 2
        padded = bytearray(b"#" * pad)
        for r in range(height):
            padded += b"#"
            padded += flat[r * width:(r + 1) * width]
            padded += b"#"
        padded += b"#" * pad
        start = padded.find(b"S")
        goal = padded.find(b"E")
        answers.append(solve_maze(padded, pad, start, goal))

    out = bytearray()
    for a in answers:
        out += str(a).encode()
        out += b"\n"
    out_path = os.path.join(out_dir, out_name)
    with open(out_path, "wb") as fh:
        fh.write(out)
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
