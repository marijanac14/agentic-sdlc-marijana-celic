from mars_rover.application.command_parser import parse_commands
from mars_rover.application.orchestrator import CommandOrchestrator
from mars_rover.domain.entities import Grid, Heading, Position, Rover


def test_command_be_001_2_s1_given_rover_1_2_n_on_5x5_when_lmlmlmlmm_then_final_state_is_1_3_n():
    # GIVEN a rover at Position(1, 2) heading N on a 5x5 grid
    rover = Rover(position=Position(1, 2), heading=Heading.N)
    grid = Grid(max_x=5, max_y=5)
    commands = parse_commands("LMLMLMLMM")

    # WHEN the parsed commands are executed in order
    result = CommandOrchestrator.execute(rover, grid, commands)

    # THEN the final state is Position(1, 3) heading N
    assert result.get_position() == Position(1, 3)
    assert result.get_heading() == Heading.N
