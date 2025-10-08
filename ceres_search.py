from __future__ import annotations
from typing import List, Tuple

WORD = "XMAS"
DIRS: Tuple[Tuple[int, int], ...] = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),          (0, 1),
    (1, -1), (1, 0), (1, 1),
)


def count_xmas(grid: List[str], word: str = WORD) -> int:
    """
    Count occurrences of `word` in `grid` in all 8 directions.

    Args:
        grid: List of equal-length strings, each a row of letters.
        word: Target word to search. Defaults to "XMAS".

    Returns:
        Total count of occurrences, allowing overlaps.
    """
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    wlen = len(word)

    def in_bounds(r: int, c: int) -> bool:
        return 0 <= r < rows and 0 <= c < cols

    total = 0
    first = word[0]

    for r in range(rows):
        row = grid[r]
        for c in range(cols):
            if row[c] != first:
                continue
            # Try every direction
            for dr, dc in DIRS:
                rr, cc = r, c
                matched = True
                for k in range(1, wlen):  # 0th already matched
                    rr += dr
                    cc += dc
                    if not in_bounds(rr, cc) or grid[rr][cc] != word[k]:
                        matched = False
                        break
                if matched:
                    total += 1

    return total


def read_grid_from_stdin() -> List[str]:
    """
    Reads a rectangular grid from stdin, stripping trailing newlines and
    ignoring empty trailing lines. Keeps internal spaces if any.
    """
    import sys
    lines = [line.rstrip("\n") for line in sys.stdin]
    # Drop leading or trailing empty lines that may appear in pasted inputs
    start = 0
    while start < len(lines) and lines[start] == "":
        start += 1
    end = len(lines)
    while end > start and lines[end - 1] == "":
        end -= 1
    grid = lines[start:end]
    if grid and len({len(row) for row in grid}) != 1:
        raise ValueError("Input is not a rectangular grid")
    return grid


if __name__ == "__main__":
    # Example usage:
    # Paste the puzzle input on stdin, then run:
    #   python3 solve.py < input.txt
    grid = read_grid_from_stdin()
    print(count_xmas(grid))
