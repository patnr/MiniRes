"""Coordinates outside the grid are refused, also by the well calculators."""

import pytest

from minires import ResSim, peaceman_WI


@pytest.mark.parametrize("xy", [(-.1, .5), (.5, -.1), (2.1, .5), (.5, 3.1)])
def test_coordinates_outside_grid_are_rejected(xy):
    model = ResSim(Lx=2, Ly=3, Nx=2, Ny=3)
    with pytest.raises(AssertionError):
        model.xy2sub(*xy)
    with pytest.raises(AssertionError):
        peaceman_WI(model, [xy], rw=.01)
