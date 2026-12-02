"""Smoke test: verify the Docker toolchain runs the test suite."""

import sys


def test_python_version_is_3_12():
    # GIVEN the image is built from python:3.12-slim
    # WHEN the test suite runs
    # THEN the interpreter reports Python 3.12
    assert sys.version_info[:2] == (3, 12)


def test_pytest_runs_a_trivial_assertion():
    # GIVEN pytest is installed in the image
    # WHEN this test executes
    # THEN a trivial assertion passes
    assert True
