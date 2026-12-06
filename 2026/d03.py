from __future__ import annotations

import aoc

TREE = "#"

GROUND = "."

ForestGrid = tuple[tuple[str, ...], ...]


def is_square(forest: ForestGrid, row: int, col: int, size: int) -> bool:
    return (
        forest[row][col] == TREE
        and forest[row + size][col] == TREE
        and forest[row][col + size] == TREE
        and forest[row + size][col + size] == TREE
    )


def count_squares(forest: ForestGrid, row: int, col: int) -> int:
    max_cols = len(forest)
    max_rows = len(forest[0])

    max_square_size = min(max_rows - row, max_cols - col)

    square_count = 0
    for square_size in range(1, max_square_size):
        if is_square(forest, row, col, square_size):
            square_count += 1

    return square_count


def analyze_forest(inp: str) -> str:
    forest = tuple(tuple(line) for line in inp.strip().splitlines())

    total_squares = 0
    for row, cells in enumerate(forest):
        for col, cell in enumerate(cells):
            if cell == TREE:
                total_squares += count_squares(forest, row, col)
    return str(total_squares)


if __name__ == "__main__":
    raise SystemExit(
        aoc.entry(analyze_forest, part2=None, year=2026, day=3),
    )


import pytest  # noqa: E402


@pytest.mark.parametrize(
    "forest,expected_squares",
    [
        ("#...#\n.....\n.....\n.....\n#...#\n", "1"),
        (".#..#\n.....\n.....\n.#..#\n.....\n", "1"),
        (".....\n.....\n.##..\n.##..\n.....\n", "1"),
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#\n", "1"),
        ("#..#\n.##.\n.##.\n#..#\n", "2"),
        ("#...#\n.....\n..#.#\n.....\n#.#.#", "2"),
        ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#\n", "2"),  # noqa: E501
        (".##..\n.##.#\n.....\n#.##.\n..##.\n", "2"),
        ("#.#.#\n.....\n#.#.#\n.....\n#.#.#\n", "5"),
        ("#####\n#####\n#####\n#####\n#####", "30"),
        (aoc.get_input(2026, 3), "366"),
    ],
)
def test_part1(forest: str, expected_squares: str) -> None:
    assert expected_squares == analyze_forest(forest)
