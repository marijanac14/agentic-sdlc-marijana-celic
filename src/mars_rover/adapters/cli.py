from mars_rover.application.command_parser import parse_commands
from mars_rover.application.orchestrator import CommandOrchestrator
from mars_rover.domain.entities import Grid, Heading, Position, Rover


def run(args: list[str]) -> str:
    max_x = int(args[0])
    max_y = int(args[1])
    start_x = int(args[2])
    start_y = int(args[3])
    heading = Heading(args[4])
    command_string = args[5]

    grid = Grid(max_x=max_x, max_y=max_y)
    rover = Rover(position=Position(start_x, start_y), heading=heading)
    commands = parse_commands(command_string)
    final = CommandOrchestrator.execute(rover, grid, commands)

    return (
        f"{final.get_position().x} {final.get_position().y} {final.get_heading().value}"
    )
