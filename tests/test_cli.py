from mars_rover.adapters.cli import run


def test_movement_fe_001_1_s1_given_args_5_5_1_2_n_lm_when_run_then_returns_0_2_w():
    # GIVEN the command python -m mars_rover 5 5 1 2 N LM
    args = ["5", "5", "1", "2", "N", "LM"]

    # WHEN run(args) is called
    result = run(args)

    # THEN it prints "0 2 W" to standard output
    assert result == "0 2 W"


def test_command_fe_001_1_s1_given_args_5_5_1_2_n_lmlmlmlmm_when_run_then_returns_1_3_n():
    # GIVEN the CLI argument list for a 5x5 grid, rover at 1 2 N, command string LMLMLMLMM
    args = ["5", "5", "1", "2", "N", "LMLMLMLMM"]

    # WHEN run(args) is called
    result = run(args)

    # THEN it returns the formatted final state "1 3 N"
    assert result == "1 3 N"


def test_grid_fe_001_1_s1_given_args_5_5_5_5_n_m_when_run_then_returns_5_5_n():
    # GIVEN the command python -m mars_rover 5 5 5 5 N M
    args = ["5", "5", "5", "5", "N", "M"]

    # WHEN run(args) is called
    result = run(args)

    # THEN it prints "5 5 N" to standard output (move blocked at north wall)
    assert result == "5 5 N"


def test_command_story_001_s2_given_rover_3_3_e_when_empty_commands_then_returns_3_3_e():
    # GIVEN a rover at Position(3, 3) heading E on a 5x5 grid and an empty command string
    args = ["5", "5", "3", "3", "E", ""]

    # WHEN run(args) is called with an empty command string
    result = run(args)

    # THEN the rover is unchanged: position (3, 3) heading E
    assert result == "3 3 E"
