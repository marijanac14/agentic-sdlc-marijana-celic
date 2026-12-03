from mars_rover.domain.entities import Command


def parse_commands(command_string):
    return [Command(character) for character in command_string]
