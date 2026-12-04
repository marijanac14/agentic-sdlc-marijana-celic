from mars_rover.domain.entities import Heading, Rover


def test_movement_story_001_s1_given_rover_heading_n_when_four_left_turns_then_heading_cycles_back_to_n():
    # GIVEN a rover with heading N
    rover = Rover(heading=Heading.N)

    # WHEN the commands L, L, L, L are applied in sequence
    rover = rover.rotate_left()
    assert rover.get_heading() == Heading.W  # after first L

    rover = rover.rotate_left()
    assert rover.get_heading() == Heading.S  # after second L

    rover = rover.rotate_left()
    assert rover.get_heading() == Heading.E  # after third L

    rover = rover.rotate_left()

    # THEN after the fourth L the heading is N
    assert rover.get_heading() == Heading.N


def test_movement_story_001_s2_given_rover_heading_e_when_three_right_turns_then_heading_is_n():
    # GIVEN a rover with heading E
    rover = Rover(heading=Heading.E)

    # WHEN the commands R, R, R are applied in sequence
    rover = rover.rotate_right()
    assert rover.get_heading() == Heading.S  # after first R

    rover = rover.rotate_right()
    assert rover.get_heading() == Heading.W  # after second R

    rover = rover.rotate_right()

    # THEN after the third R the heading is N
    assert rover.get_heading() == Heading.N
