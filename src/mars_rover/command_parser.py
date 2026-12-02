from enum import Enum


class Command(Enum):
    LEFT = "L"
    RIGHT = "R"
    MOVE = "M"


def parse_commands(command_string):
    return [Command(character) for character in command_string]
