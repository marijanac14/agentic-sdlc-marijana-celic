from mars_rover.domain.entities import Command, Grid, Rover
from mars_rover.domain.services import MovementService


class CommandOrchestrator:
    @staticmethod
    def execute(rover: Rover, grid: Grid, commands: list[Command]) -> Rover:
        for command in commands:
            if command is Command.LEFT:
                rover = rover.rotate_left()
            elif command is Command.RIGHT:
                rover = rover.rotate_right()
            elif command is Command.MOVE:
                rover = MovementService.execute_command(rover, grid, command)
        return rover
