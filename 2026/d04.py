from __future__ import annotations

from itertools import batched
from itertools import zip_longest

import aoc


def find_shortest_printing_instruction(barcode: str) -> str:
    letters = tuple(barcode)

    for length in range(1, len(letters) + 1):
        columns = list(zip_longest(*batched(letters, length), fillvalue="?"))
        instruction = ""
        for column in columns:
            column_set = set(column)
            if "?" in column_set:
                column_set.remove("?")
            if not column_set:
                column_set.add("r")
            if len(column_set) > 1:
                break
            else:
                instruction += next(iter(column_set))
        else:
            return instruction

    raise AssertionError("There should always be an answer by the end.")


def part1(inp: str) -> int:
    barcodes = inp.strip().splitlines()

    total = 0
    for barcode in barcodes:
        total += len(find_shortest_printing_instruction(barcode))

    return total


if __name__ == "__main__":
    raise SystemExit(
        aoc.entry(part1, part2=None, year=2026, day=4),
    )


import pytest  # noqa: E402


@pytest.mark.parametrize(
    "inp,result",
    [
        ("rgbrgbrgbr\n", 3),
        ("?rv\n", 2),
        ("o??v???y\n", 5),
        ("??bg?v??\n", 4),
        ("??b?????\n", 1),
        ("???\n", 1),
        (
            "rgbrgbrgbr\n"
            "?rv\n"
            "o??v???y\n"
            "??bg?v??\n"
            "??b?????\n"
            "???\n",
            16,
        ),
        (aoc.get_input(2026, 4), 8119),
    ],
)
def test_part1(inp: str, result: int) -> None:
    assert result == part1(inp)
