from mars_rover.domain.entities import Heading, Rover


def test_movement_be_001_1_s1_given_rover_heading_n_when_rotate_left_then_heading_is_w():
    # GIVEN a Rover initialised with heading N
    rover = Rover(heading=Heading.N)

    # WHEN rotate_left() is called
    rover = rover.rotate_left()

    # THEN get_heading() returns W
    assert rover.get_heading() == Heading.W


def test_movement_be_001_1_s2_given_rover_heading_e_when_rotate_right_then_heading_is_s():
    # GIVEN a Rover initialised with heading E
    rover = Rover(heading=Heading.E)

    # WHEN rotate_right() is called
    rover = rover.rotate_right()

    # THEN get_heading() returns S
    assert rover.get_heading() == Heading.S
