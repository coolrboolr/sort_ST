import pytest

from sort_dispatch import sort


@pytest.mark.parametrize(
    ("width", "height", "length", "mass", "expected"),
    [
        (10, 10, 10, 1, "STANDARD"),
        (100, 100, 100, 1, "SPECIAL"),  # volume exactly 1,000,000
        (150, 10, 10, 1, "SPECIAL"),  # single-dimension bulky cutoff
        (149.9, 10, 10, 1, "STANDARD"),  # just under dimension cutoff
        (10, 10, 10, 20, "SPECIAL"),  # heavy cutoff
        (10, 10, 10, 19.99, "STANDARD"),  # just under heavy cutoff
        (150, 10, 10, 20, "REJECTED"),  # both heavy and bulky
        (100, 100, 100, 20, "REJECTED"),  # both via volume + mass
        (-1, 10, 10, 10, "REJECTED"),  # invalid measurement -> rejected lane
    ],
)
def test_sort(width, height, length, mass, expected):
    assert sort(width, height, length, mass) == expected
