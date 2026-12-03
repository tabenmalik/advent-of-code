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


if __name__ == "__main__":
    raise SystemExit(
        aoc.entry(part1, part2=None, year=2026, day=2),
    )


import pytest  # noqa: E402


@pytest.mark.parametrize(
    "program,total_distance",
    [
        ("o", "1"),
        ("y", "2"),
        ("g", "3"),
        ("b", "4"),
        ("v", "5"),
        ("r", "6"),
        ("obbvb", "16"),
        (aoc.get_input(2026, 2), "3568"),
    ],
)
def test_part1(program: str, total_distance: str) -> None:
    assert total_distance == part1(program)
