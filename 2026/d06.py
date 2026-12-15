from __future__ import annotations

import aoc

type Graph = dict[int, set[int]]


def strip_layer(lights: Graph) -> None:
    to_strip = {light for light in lights if len(lights[light]) < 4}

    for neighbors in lights.values():
        neighbors -= to_strip

    for light in to_strip:
        del lights[light]


def find_center(lights: Graph) -> int:
    while len(lights) != 1:
        strip_layer(lights)
    return next(iter(lights))


def build_lights(s: str) -> Graph:
    lights: Graph = {}
    for line in s.strip().splitlines():
        light_str, _, rest = line.partition("-")
        neighbors: set[int] = {int(i) for i in rest.split(",")}
        lights[int(light_str)] = set(neighbors)

    for light, neighbors in list(lights.items()):
        for neighbor in neighbors:
            lights.setdefault(neighbor, set()).add(light)

    return lights


def part1(inp: str) -> int:
    lights = build_lights(inp)
    return find_center(lights)


if __name__ == "__main__":
    raise SystemExit(
        aoc.entry(part1, part2=None, year=2026, day=6),
    )


import pytest  # noqa: E402


@pytest.mark.parametrize(
    "inp,result",
    [
        (
            "7-8\n"
            "6-9,8\n"
            "1-4,6\n"
            "5-7,6,2\n"
            "9-2,4\n"
            "3-1\n"
            "8-3\n",
            6,
        ),
        (aoc.get_input(2026, 6), 1282),
    ],
)
def test_part1(inp: str, result: int) -> None:
    assert result == part1(inp)
