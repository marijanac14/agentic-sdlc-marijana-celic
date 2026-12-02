from mars_rover.domain.entities import Heading, Rover


def test_movement_be_001_1_s1_given_rover_heading_n_when_rotate_left_then_heading_is_w():
    # GIVEN a Rover initialised with heading N
    rover = Rover(heading=Heading.N)

    # WHEN rotate_left() is called
    rover.rotate_left()

    # THEN get_heading() returns W
    assert rover.get_heading() == Heading.W
