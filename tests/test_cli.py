from mars_rover.adapters.cli import run


def test_command_fe_001_1_s1_given_args_5_5_1_2_n_lmlmlmlmm_when_run_then_returns_1_3_n():
    # GIVEN the CLI argument list for a 5x5 grid, rover at 1 2 N, command string LMLMLMLMM
    args = ["5", "5", "1", "2", "N", "LMLMLMLMM"]

    # WHEN run(args) is called
    result = run(args)

    # THEN it returns the formatted final state "1 3 N"
    assert result == "1 3 N"
