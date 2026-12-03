from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True)
class Position:
    x: int
    y: int


class Heading(Enum):
    N = "N"
    E = "E"
    S = "S"
    W = "W"


class Command(Enum):
    LEFT = "L"
    RIGHT = "R"
    MOVE = "M"


_LEFT_OF = {
    Heading.N: Heading.W,
    Heading.W: Heading.S,
    Heading.S: Heading.E,
    Heading.E: Heading.N,
}

_RIGHT_OF = {
    Heading.N: Heading.E,
    Heading.E: Heading.S,
    Heading.S: Heading.W,
    Heading.W: Heading.N,
}


class Rover:
    def __init__(self, heading: Heading, position: Position | None = None) -> None:
        self._heading = heading
        self._position = position if position is not None else Position(0, 0)

    def get_heading(self) -> Heading:
        return self._heading

    def get_position(self) -> Position:
        return self._position

    def rotate_left(self) -> "Rover":
        return Rover(heading=_LEFT_OF[self._heading], position=self._position)

    def rotate_right(self) -> "Rover":
        return Rover(heading=_RIGHT_OF[self._heading], position=self._position)


class Grid:
    def __init__(self, max_x: int, max_y: int) -> None:
        self._max_x = max_x
        self._max_y = max_y

    def is_within_bounds(self, position: Position) -> bool:
        return 0 <= position.x <= self._max_x and 0 <= position.y <= self._max_y
