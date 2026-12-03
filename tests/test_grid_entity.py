from mars_rover.domain.entities import Grid, Position


def test_grid_be_001_1_s1_given_grid_5x5_when_is_within_bounds_3_3_then_returns_true():
    # GIVEN a Grid with max_x=5, max_y=5
    grid = Grid(max_x=5, max_y=5)

    # WHEN is_within_bounds(Position(3, 3)) is called
    result = grid.is_within_bounds(Position(3, 3))

    # THEN it returns True
    assert result is True


def test_grid_be_001_1_s2_given_grid_5x5_when_is_within_bounds_5_5_then_returns_true():
    # GIVEN a Grid with max_x=5, max_y=5
    grid = Grid(max_x=5, max_y=5)

    # WHEN is_within_bounds(Position(5, 5)) is called (upper boundary)
    result = grid.is_within_bounds(Position(5, 5))

    # THEN it returns True (boundary is inclusive)
    assert result is True


def test_grid_be_001_1_s3_given_grid_5x5_when_is_within_bounds_6_3_then_returns_false():
    # GIVEN a Grid with max_x=5, max_y=5
    grid = Grid(max_x=5, max_y=5)

    # WHEN is_within_bounds(Position(6, 3)) is called (x exceeds max_x)
    result = grid.is_within_bounds(Position(6, 3))

    # THEN it returns False
    assert result is False


def test_grid_be_001_1_s4_given_grid_5x5_when_is_within_bounds_2_negative1_then_returns_false():
    # GIVEN a Grid with max_x=5, max_y=5
    grid = Grid(max_x=5, max_y=5)

    # WHEN is_within_bounds(Position(2, -1)) is called (negative y coordinate)
    result = grid.is_within_bounds(Position(2, -1))

    # THEN it returns False
    assert result is False
