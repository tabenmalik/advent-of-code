from __future__ import annotations

import aoc

WAYPOINT = "roygbv"


def part1(program: str) -> str:
    "What distance would the program cause the robot to travel?"
    waypoint_indices = {char: i for i, char in enumerate(WAYPOINT)}

    program = program.strip()
    total_distance = 0
    for program_step in program:
        next_index = waypoint_indices[program_step]
        current_index = total_distance % len(WAYPOINT)
        step_distance = (next_index - current_index) % len(WAYPOINT)
        if step_distance == 0:
            step_distance = len(WAYPOINT)

        total_distance += step_distance

    return str(total_distance)


def part2(program: str) -> str:
    program = program.strip()

    waypoint_indices = {char: i for i, char in enumerate(WAYPOINT)}
    waypoint_indices["r"] = len(WAYPOINT)

    program_maximized = ''.join(
        sorted(program, key=lambda char: waypoint_indices[char], reverse=True),
    )

    return part1(program_maximized)


if __name__ == "__main__":
    raise SystemExit(
        aoc.entry(part1, part2=part2, year=2026, day=2),
    )


import pytest  # noqa: E402


@pytest.mark.parametrize(
    "program,total_distance",
    [
        ("o\n", "1"),
        ("y\n", "2"),
        ("g\n", "3"),
        ("b\n", "4"),
        ("v\n", "5"),
        ("r\n", "6"),
        ("obbvb\n", "16"),
        (aoc.get_input(2026, 2), "3568"),
    ],
)
def test_part1(program: str, total_distance: str) -> None:
    assert total_distance == part1(program)


@pytest.mark.parametrize(
    "program,total_distance",
    [
        ("o\n", "1"),
        ("y\n", "2"),
        ("g\n", "3"),
        ("b\n", "4"),
        ("v\n", "5"),
        ("r\n", "6"),
        ("vrvbvg\n", "33"),
        ("groovyyoyo\n", "55"),
        ("roygbvroygbvroygbv\n", "103"),
    ],
)
def test_part2(program: str, total_distance: str) -> None:
    assert total_distance == part2(program)
