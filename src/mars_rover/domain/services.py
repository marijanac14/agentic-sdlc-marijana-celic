from mars_rover.domain.entities import Command, Grid, Heading, Position, Rover

_DELTA = {
    Heading.N: (0, 1),
    Heading.E: (1, 0),
    Heading.S: (0, -1),
    Heading.W: (-1, 0),
}


class MovementService:
    @staticmethod
    def execute_command(rover: Rover, grid: Grid, command: Command) -> Rover:
        if command is Command.MOVE:
            dx, dy = _DELTA[rover.get_heading()]
            new_position = Position(
                rover.get_position().x + dx, rover.get_position().y + dy
            )
            if not grid.is_within_bounds(new_position):
                return rover
            return Rover(position=new_position, heading=rover.get_heading())
        return rover
