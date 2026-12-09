from __future__ import annotations

from typing import NamedTuple

import aoc

TREE = "#"

GROUND = "."

ForestGrid = tuple[tuple[str, ...], ...]


class Position(NamedTuple):
    row: int
    col: int


class SquareCoords(NamedTuple):
    upper_left: Position
    upper_right: Position
    lower_right: Position
    lower_left: Position


def is_in_bounds(forest: ForestGrid, pos: Position) -> bool:
    return (
        pos[0] >= 0
        and pos[0] < len(forest)
        and pos[1] >= 0
        and pos[1] < len(forest[0])
    )


def is_square_of_trees(forest: ForestGrid, coords: SquareCoords) -> bool:
    return (
        is_in_bounds(forest, coords.lower_left)
        and is_in_bounds(forest, coords.lower_right)
        and is_in_bounds(forest, coords.upper_right)
        and forest[coords.upper_left.row][coords.upper_left.col] == TREE
        and forest[coords.upper_right.row][coords.upper_right.col] == TREE
        and forest[coords.lower_right.row][coords.lower_right.col] == TREE
        and forest[coords.lower_left.row][coords.lower_left.col] == TREE
    )


def create_square_coords(
    pos: Position,
    size: int,
    rotate: int = 0,
) -> SquareCoords:
    return SquareCoords(
        pos,
        Position(pos[0] + rotate, pos[1] + size - rotate),
        Position(pos[0] + size, pos[1] + size - rotate - rotate),
        Position(pos[0] + size - rotate, pos[1] - rotate),
    )


def count_squares(
    forest: ForestGrid,
    pos: Position,
    with_rotations: bool = False,
) -> int:
    max_cols = len(forest)
    max_rows = len(forest[0])

    max_square_size = min(max_cols, max_rows)

    square_count = 0
    for square_size in range(1, max_square_size - pos.row):
        if not with_rotations:
            max_rotations = 1
        else:
            max_rotations = square_size

        for rotation in range(0, max_rotations):
            if pos.col - rotation < 0:
                continue
            square_coords = create_square_coords(pos, square_size, rotation)
            if is_square_of_trees(forest, square_coords):
                square_count += 1

    return square_count


def analyze_forest(inp: str, with_rotations: bool = False) -> str:
    forest = tuple(tuple(line) for line in inp.strip().splitlines())

    total_squares = 0
    for row, cells in enumerate(forest):
        for col, cell in enumerate(cells):
            if cell == TREE:
                total_squares += count_squares(
                    forest,
                    Position(row, col), with_rotations,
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
    ),
)
def test_part2(forest: str, expected_squares: str) -> None:
    assert expected_squares == analyze_forest_with_rotations(forest)
