from mars_rover.domain.entities import Command, Grid, Heading, Position, Rover
from mars_rover.domain.services import MovementService


def test_grid_be_001_2_s1_given_rover_at_3_5_heading_n_on_5x5_when_move_then_position_stays_3_5():
    # GIVEN a Grid with max_x=5, max_y=5 and a Rover at Position(3, 5) with heading N
    grid = Grid(max_x=5, max_y=5)
    rover = Rover(position=Position(3, 5), heading=Heading.N)

    # WHEN MovementService.execute_command(rover, grid, Command.MOVE) is called
    result = MovementService.execute_command(rover, grid, Command.MOVE)

    # THEN the returned rover's position is Position(3, 5) and heading is N
    assert result.get_position() == Position(3, 5)
    assert result.get_heading() == Heading.N
