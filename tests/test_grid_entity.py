from mars_rover.domain.entities import Grid, Position


def test_grid_be_001_1_s1_given_grid_5x5_when_is_within_bounds_3_3_then_returns_true():
    # GIVEN a Grid with max_x=5, max_y=5
    grid = Grid(max_x=5, max_y=5)

    # WHEN is_within_bounds(Position(3, 3)) is called
    result = grid.is_within_bounds(Position(3, 3))

    # THEN it returns True
    assert result is True
