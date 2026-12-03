from mars_rover.application.command_parser import parse_commands
from mars_rover.domain.entities import Command


def test_command_be_001_1_s1_given_lmr_when_parsed_then_left_move_right():
    # GIVEN the input command string "LMR"
    command_string = "LMR"

    # WHEN the command parser runs
    result = parse_commands(command_string)

    # THEN it returns the ordered commands [LEFT, MOVE, RIGHT]
    assert result == [Command.LEFT, Command.MOVE, Command.RIGHT]
