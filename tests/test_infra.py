"""Infrastructure tests: verify package imports and entry point execution."""

import os
import subprocess
import sys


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


def test_command_infra_001_1_s1_given_package_on_path_when_run_as_module_then_exits_0_and_prints_result():
    # GIVEN the mars_rover package is available on the path
    repo_root = os.path.join(os.path.dirname(__file__), "..")
    env = {**os.environ, "PYTHONPATH": "src"}

    # WHEN I run `python -m mars_rover 5 5 1 2 N LMLMLMLMM`
    result = subprocess.run(
        [sys.executable, "-m", "mars_rover", "5", "5", "1", "2", "N", "LMLMLMLMM"],
        cwd=os.path.abspath(repo_root),
        env=env,
        capture_output=True,
        text=True,
    )

    # THEN the entry point exits 0 with no import error and prints a non-empty result line
    assert result.returncode == 0
    assert result.stdout.strip() != ""
