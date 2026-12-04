"""Infrastructure tests: verify package imports and entry point execution."""


def test_movement_infra_001_1_s1_given_package_importable_when_import_rover_then_succeeds():
    # GIVEN the mars_rover package is installed in the virtual environment
    # WHEN a Python process runs `from mars_rover.domain.entities import Rover`
    from mars_rover.domain.entities import Rover

    # THEN the import succeeds with no errors
    assert Rover is not None


def test_grid_infra_001_1_s1_given_package_importable_when_import_grid_then_succeeds():
    # GIVEN the mars_rover package is installed in the virtual environment
    # WHEN a Python process runs `from mars_rover.domain.entities import Grid`
    from mars_rover.domain.entities import Grid

    # THEN the import succeeds with no errors
    assert Grid is not None
