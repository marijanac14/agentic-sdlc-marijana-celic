from enum import Enum


class Heading(Enum):
    N = "N"
    E = "E"
    S = "S"
    W = "W"


_LEFT_OF = {
    Heading.N: Heading.W,
    Heading.W: Heading.S,
    Heading.S: Heading.E,
    Heading.E: Heading.N,
}


class Rover:
    def __init__(self, heading: Heading) -> None:
        self._heading = heading

    def get_heading(self) -> Heading:
        return self._heading

    def rotate_left(self) -> None:
        self._heading = _LEFT_OF[self._heading]
