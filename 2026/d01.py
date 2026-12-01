from __future__ import annotations

import math
from collections import Counter

import aoc


def part1(inp: str) -> str:
    ids = tuple(int(s) for s in inp.strip().splitlines())
    counter = Counter(ids)
    most_common_3_ids = tuple(p[0] for p in counter.most_common(3))
    return str(math.prod(most_common_3_ids))


def part2(inp: str) -> str:
    ids = tuple(int(s) for s in inp.strip().splitlines())
    counter = Counter(ids)
    least_common_3_ids = tuple(p[0] for p in counter.most_common()[-3:])
    return str(math.prod(least_common_3_ids))


if __name__ == "__main__":
    raise SystemExit(
        aoc.entry(part1, part2=part2, year=2026, day=1),
    )


import pytest  # noqa: E402


@pytest.mark.parametrize(
    "inp,result",
    [
        ("57", "57"),
        ("57\n", "57"),
        ("100\n100\n", "100"),
        ("1\n2\n3\n", "6"),
        (
            "57\n57\n55\n57\n76\n78\n57\n"
            "45\n43\n78\n43\n76\n43\n78\n"
            "57\n45\n57\n76\n43\n43\n76\n",
            "186276",
        ),
    ],
)
def test_part1(inp: str, result: str) -> None:
    assert result == part1(inp)


@pytest.mark.parametrize(
    "inp,result",
    [
        (
            "57\n57\n55\n57\n76\n78\n57\n"
            "45\n43\n78\n43\n76\n43\n78\n"
            "57\n45\n57\n76\n43\n43\n76\n",
            "193050",
        ),
    ],
)
def test_part2(inp: str, result: str) -> None:
    assert result == part2(inp)
