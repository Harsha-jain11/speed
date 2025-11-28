import pytest
from speed import calculate_speed

def test_calculate_speed():
    assert calculate_speed(50, 2) == 25

def test_calculate_speed_zero():
    with pytest.raises(ValueError):
        calculate_speed(50, 0)
