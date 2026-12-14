from __future__ import annotations

import re
from itertools import product
from typing import Protocol
from typing import Self

import aoc

MAX_TIME = 10000


class MicrowaveButton(Protocol):
    def apply(self, current_time: int) -> int: ...

    @classmethod
    def matches(cls, button_str: str) -> bool: ...


class Append:
    re = re.compile(r"\[(\d+)\]")

    def __init__(self, value: int):
        self._value = value

    @classmethod
    def fromString(cls, button_str: str) -> Self:
        match = cls.re.fullmatch(button_str)
        assert match is not None
        value = match.group(1)
        return cls(int(value))

    def apply(self, current_time: int) -> int:
        value = int(str(current_time) + str(self._value))
        return value if value < MAX_TIME else current_time

    @classmethod
    def matches(cls, button_str: str) -> bool:
        return cls.re.fullmatch(button_str) is not None

    def __repr__(self) -> str:
        return f"[{self._value}]"


class Multiply:
    re = re.compile(r"\[\*(\d+)\]")

    def __init__(self, value: int):
        self._value = value

    @classmethod
    def fromString(cls, button_str: str) -> Self:
        match = cls.re.fullmatch(button_str)
        assert match is not None
        value = match.group(1)
        return cls(int(value))

    def apply(self, current_time: int) -> int:
        value = current_time * self._value
        return value if value < MAX_TIME else current_time

    @classmethod
    def matches(cls, button_str: str) -> bool:
        return cls.re.fullmatch(button_str) is not None

    def __repr__(self) -> str:
        return f"[*{self._value}]"


class Divide:
    re = re.compile(r"\[/(\d+)\]")

    def __init__(self, value: int):
        self._value = value

    @classmethod
    def fromString(cls, button_str: str) -> Self:
        match = cls.re.fullmatch(button_str)
        assert match is not None
        value = match.group(1)
        return cls(int(value))

    def apply(self, current_time: int) -> int:
        value = current_time // self._value
        return value if value < MAX_TIME else current_time

    @classmethod
    def matches(cls, button_str: str) -> bool:
        return cls.re.fullmatch(button_str) is not None

    def __repr__(self) -> str:
        return f"[/{self._value}]"


class Replace:
    re = re.compile(r"\[(\d+)->(\d+)\]")

    def __init__(self, target: int, replacement: int):
        self._target = target
        self._replacement = replacement

    @classmethod
    def fromString(cls, button_str: str) -> Self:
        match = cls.re.fullmatch(button_str)
        assert match is not None
        target = int(match.group(1))
        replacement = int(match.group(2))
        return cls(target, replacement)

    def apply(self, current_time: int) -> int:
        value = int(
            str(current_time).replace(
                str(self._target),
                str(self._replacement),
            ),
        )
        return value if value < MAX_TIME else current_time

    @classmethod
    def matches(cls, button_str: str) -> bool:
        return cls.re.fullmatch(button_str) is not None

    def __repr__(self) -> str:
        return f"[{self._target}->{self._replacement}]"


class Octal:
    re = re.compile(r"\[oct\]")

    @classmethod
    def fromString(cls, button_str: str) -> Self:
        return cls()

    def apply(self, current_time: int) -> int:
        value = int(oct(current_time)[2:])
        return value if value < MAX_TIME else current_time

    @classmethod
    def matches(cls, button_str: str) -> bool:
        return cls.re.fullmatch(button_str) is not None

    def __repr__(self) -> str:
        return "[oct]"


class Backspace:
    re = re.compile(r"\[bksp\]")

    @classmethod
    def fromString(cls, button_str: str) -> Self:
        return cls()

    def apply(self, current_time: int) -> int:
        value = int(str(current_time)[:-1] or 0)
        return value if value < MAX_TIME else current_time

    @classmethod
    def matches(cls, button_str: str) -> bool:
        return cls.re.fullmatch(button_str) is not None

    def __repr__(self) -> str:
        return "[bksp]"


def parse_buttons(button_line: str) -> tuple[MicrowaveButton, ...]:
    buttons: list[MicrowaveButton] = []
    for button_str in button_line.strip().split():
        if Append.matches(button_str):
            buttons.append(Append.fromString(button_str))
        elif Multiply.matches(button_str):
            buttons.append(Multiply.fromString(button_str))
        elif Divide.matches(button_str):
            buttons.append(Divide.fromString(button_str))
        elif Replace.matches(button_str):
            buttons.append(Replace.fromString(button_str))
        elif Octal.matches(button_str):
            buttons.append(Octal.fromString(button_str))
        elif Backspace.matches(button_str):
            buttons.append(Backspace.fromString(button_str))

    return tuple(buttons)


def compute_button_presses(button_combo: tuple[MicrowaveButton, ...]) -> int:
    current_time = 0
    for button in button_combo:
        current_time = button.apply(current_time)

    return current_time


def part1(inp: str) -> int:
    buttons = parse_buttons(inp)

    results = set()
    for length in range(1, 4):
        for button_combo in product(buttons, repeat=length):
            result = compute_button_presses(button_combo)
            results.add(result)

    return sum(results)


def part2(inp: str) -> int:
    buttons = parse_buttons(inp)

    results = {0}
    combos: list[tuple[MicrowaveButton, ...]] = [
        (button,) for button in buttons
    ]

    while combos:
        combo = combos.pop()
        result = compute_button_presses(combo)
        if result in results:
            continue
        results.add(result)
        for button in buttons:
            combos.append((*combo, button))

    return sum(results)


if __name__ == "__main__":
    raise SystemExit(
        aoc.entry(part1, part2=part2, year=2026, day=5),
    )


import pytest  # noqa: E402


@pytest.mark.parametrize(
    "inp,result",
    [
        ("[9] [9] [9]\n", 1107),
        ("[9] [*9] [/2] [1->9] [oct] [bksp]\n", 4268),
        (aoc.get_input(2026, 5), 24342),
    ],
)
def test_part1(inp: str, result: int) -> None:
    assert result == part1(inp)


@pytest.mark.parametrize(
    "inp,result",
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]\n", 35332647),
        (aoc.get_input(2026, 6), 38080805),
    ],
)
def test_part2(inp: str, result: int) -> None:
    assert result == part2(inp)
