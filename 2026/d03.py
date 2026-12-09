from __future__ import annotations

import aoc

TREE = "#"

GROUND = "."

ForestGrid = tuple[tuple[str, ...], ...]
Position = tuple[int, int]


def is_square_of_trees(
    forest: ForestGrid,
    upper_left: Position,
    size: int,
    rotate: int = 0,
) -> bool:
    rows = len(forest)
    cols = len(forest[0])

    upper_right = (upper_left[0] + rotate, upper_left[1] + size - 1 - rotate)
    if not (
        0 <= upper_right[0] < rows
        and 0 <= upper_right[1] < cols
    ):
        return False

    lower_right = (
        upper_left[0] + size - 1,
        upper_left[1] + size - 1 - rotate - rotate,
    )
    if not (
        0 <= lower_right[0] < rows
        and 0 <= lower_right[1] < cols
    ):
        return False

    lower_left = (upper_left[0] + size - 1 - rotate, upper_left[1] - rotate)
    if not (
        0 <= lower_left[0] < rows
        and 0 <= lower_left[1] < cols
    ):
        return False

    return (
        forest[upper_left[0]][upper_left[1]] == TREE
        and forest[upper_right[0]][upper_right[1]] == TREE
        and forest[lower_right[0]][lower_right[1]] == TREE
        and forest[lower_left[0]][lower_left[1]] == TREE
    )


def count_rotating_squares(
    forest: ForestGrid,
    pos: Position,
) -> int:
    max_square_size = min(len(forest), len(forest[0]))

    square_count = 0
    for square_size in range(2, max_square_size - pos[0] + 1):
        for rotation in range(0, square_size - 1):
            if is_square_of_trees(forest, pos, square_size, rotation):
                square_count += 1

    return square_count


def count_squares(
    forest: ForestGrid,
    pos: Position,
) -> int:
    max_square_size = min(len(forest), len(forest[0]))

    square_count = 0
    for square_size in range(2, max_square_size - pos[0] + 1):
        if is_square_of_trees(forest, pos, square_size):
            square_count += 1

    return square_count


def analyze_forest(inp: str, with_rotations: bool = False) -> str:
    forest = tuple(tuple(line) for line in inp.strip().splitlines())

    count = count_rotating_squares if with_rotations else count_squares

    total_squares = 0
    for row, cells in enumerate(forest[:-1]):
        for col, cell in enumerate(cells[:-1]):
            if cell == TREE:
                total_squares += count(
                    forest,
                    (row, col),
                )
    return str(total_squares)


def analyze_forest_with_rotations(inp: str) -> str:
    return analyze_forest(inp, with_rotations=True)


if __name__ == "__main__":
    raise SystemExit(
        aoc.entry(
            analyze_forest,
            part2=analyze_forest_with_rotations,
            year=2026,
            day=3,
        ),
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


@pytest.mark.parametrize(
    ("forest", "expected_squares"),
    (
        ("#...#\n.....\n.....\n.....\n#...#\n", "1"),
        (".#...\n....#\n.....\n#....\n...#.\n", "1"),
        ("..#..\n.....\n#...#\n.....\n..#..\n", "1"),
        ("....#..\n.......\n#......\n.......\n......#\n.......\n..#....\n", "1"),  # noqa: E501
        ("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#\n", "6"),  # noqa: E501
        ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..\n", "6"),  # noqa: E501
        pytest.param(
            "#.###\n.##.#\n##.##\n.#.#.\n.##.#\n",
            "5", id="5-squares",
        ),
        ("#######\n#######\n#######\n#######\n#######\n#######\n#######\n", "196"),  # noqa: E501
        (aoc.get_input(2026, 3), "1696"),
    ),
)
def test_part2(forest: str, expected_squares: str) -> None:
    assert expected_squares == analyze_forest_with_rotations(forest)
