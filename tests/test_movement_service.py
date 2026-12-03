from mars_rover.domain.entities import Command, Grid, Heading, Position, Rover
from mars_rover.domain.services import MovementService


def test_movement_be_002_1_s1_given_rover_at_2_2_heading_n_when_move_then_position_is_2_3():
    # GIVEN a Rover at Position(2, 2) with heading N
    rover = Rover(position=Position(2, 2), heading=Heading.N)
    grid = Grid(max_x=5, max_y=5)

    # WHEN MovementService.execute_command(rover, grid, Command.MOVE) is called
    result = MovementService.execute_command(rover, grid, Command.MOVE)

    # THEN the returned rover's position is Position(2, 3)
    assert result.get_position() == Position(2, 3)


def test_movement_be_002_1_s2_given_rover_at_0_0_heading_e_when_move_then_position_is_1_0():
    # GIVEN a Rover at Position(0, 0) with heading E on a 5x5 grid
    rover = Rover(position=Position(0, 0), heading=Heading.E)
    grid = Grid(max_x=5, max_y=5)

    # WHEN MovementService.execute_command(rover, grid, Command.MOVE) is called
    result = MovementService.execute_command(rover, grid, Command.MOVE)

    # THEN the returned rover's position is Position(1, 0)
    assert result.get_position() == Position(1, 0)


def test_movement_be_002_1_s3_given_rover_at_3_3_heading_s_when_move_then_position_is_3_2():
    # GIVEN a Rover at Position(3, 3) with heading S on a 5x5 grid
    rover = Rover(position=Position(3, 3), heading=Heading.S)
    grid = Grid(max_x=5, max_y=5)

    # WHEN MovementService.execute_command(rover, grid, Command.MOVE) is called
    result = MovementService.execute_command(rover, grid, Command.MOVE)

    # THEN the returned rover's position is Position(3, 2)
    assert result.get_position() == Position(3, 2)


def test_movement_be_002_1_s4_given_rover_at_2_1_heading_w_when_move_then_position_is_1_1():
    # GIVEN a Rover at Position(2, 1) with heading W on a 5x5 grid
    rover = Rover(position=Position(2, 1), heading=Heading.W)
    grid = Grid(max_x=5, max_y=5)

    # WHEN MovementService.execute_command(rover, grid, Command.MOVE) is called
    result = MovementService.execute_command(rover, grid, Command.MOVE)

    # THEN the returned rover's position is Position(1, 1)
    assert result.get_position() == Position(1, 1)
