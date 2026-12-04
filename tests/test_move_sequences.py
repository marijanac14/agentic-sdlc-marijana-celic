from mars_rover.adapters.cli import run


def test_movement_story_002_s1_given_rover_2_2_n_on_5x5_when_move_then_position_is_2_3():
    # GIVEN a rover at position (2, 2) facing N on a 5x5 plateau
    args = ["5", "5", "2", "2", "N", "M"]

    # WHEN the command M is applied
    result = run(args)

    # THEN the rover's position is (2, 3) and heading remains N
    assert result == "2 3 N"


def test_movement_story_002_s2_given_rover_1_2_n_on_5x5_when_lm_lm_then_position_is_0_1_s():
    # GIVEN a rover at position (1, 2) facing N on a 5x5 plateau
    args = ["5", "5", "1", "2", "N", "LMLM"]

    # WHEN the commands L, M, L, M are applied in sequence
    result = run(args)

    # THEN the rover's final position is (0, 1) and final heading is S
    assert result == "0 1 S"
