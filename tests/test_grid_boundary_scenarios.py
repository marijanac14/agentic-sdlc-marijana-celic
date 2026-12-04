from mars_rover.adapters.cli import run


def test_grid_story_001_s1_given_rover_3_5_n_on_5x5_when_move_then_stays_at_3_5_n():
    # GIVEN a 5x5 plateau and a rover at position (3, 5) facing N
    args = ["5", "5", "3", "5", "N", "M"]

    # WHEN the command M is applied
    result = run(args)

    # THEN the rover's position remains (3, 5) and heading remains N
    assert result == "3 5 N"


def test_grid_story_001_s2_given_rover_5_2_e_on_5x5_when_move_then_stays_at_5_2_e():
    # GIVEN a 5x5 plateau and a rover at position (5, 2) facing E
    args = ["5", "5", "5", "2", "E", "M"]

    # WHEN the command M is applied
    result = run(args)

    # THEN the rover's position remains (5, 2) and heading remains E
    assert result == "5 2 E"


def test_grid_story_001_s3_given_rover_1_0_s_on_5x5_when_move_then_stays_at_1_0_s():
    # GIVEN a 5x5 plateau and a rover at position (1, 0) facing S
    args = ["5", "5", "1", "0", "S", "M"]

    # WHEN the command M is applied
    result = run(args)

    # THEN the rover's position remains (1, 0) and heading remains S
    assert result == "1 0 S"


def test_grid_story_001_s4_given_rover_4_4_e_on_5x5_when_move_then_position_is_5_4_e():
    # GIVEN a 5x5 plateau and a rover at position (4, 4) facing E
    args = ["5", "5", "4", "4", "E", "M"]

    # WHEN the command M is applied
    result = run(args)

    # THEN the rover's position is (5, 4) and heading remains E (boundary is reachable)
    assert result == "5 4 E"
