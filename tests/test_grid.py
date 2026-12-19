"""Physical coordinates must stay inside the grid, including for well queries."""

import numpy as np
import pytest

from minires import ResSim, peaceman_WI
from minires.grid import Grid2D


@pytest.mark.parametrize("scale", [1e-6, 1., 1e6])
@pytest.mark.parametrize("x, y", [
    (-.1, .5), (.5, -.1),
    ([.5, -.1], [.5, .5]), ([.5, .5], [.5, -.1]),
    (2.1, .5), (.5, 3.1),
])
def test_coordinates_outside_grid_are_rejected(scale, x, y):
    """Refuse either exterior edge, for scalars and batches in any length unit."""
    grid = Grid2D(Lx=2*scale, Ly=3*scale, Nx=2, Ny=3)
    with pytest.raises(AssertionError):
        grid.xy2sub(scale*np.asarray(x), scale*np.asarray(y))


@pytest.mark.parametrize("scale", [1e-6, 1., 1e6])
def test_coordinate_boundaries_and_centres(scale):
    """The four corners and every cell centre still map to their own cells."""
    grid = Grid2D(Lx=2*scale, Ly=3*scale, Nx=2, Ny=3)
    corners = grid.xy2sub([0, grid.Lx, 0, grid.Lx], [0, 0, grid.Ly, grid.Ly])
    assert np.array_equal(corners, [[0, 1, 0, 1], [0, 0, 2, 2]])
    assert np.array_equal(grid.xy2sub(*grid.mesh), np.indices(grid.shape))


@pytest.mark.parametrize("xy", [[-.1, .5], [.5, -.1]])
def test_well_index_rejects_negative_coordinates(xy):
    """A negative NumPy index must not sample permeability at the opposite edge."""
    model = ResSim(Lx=2, Ly=3, Nx=2, Ny=3,
                   K=np.array([[1., 2., 3.], [7., 8., 9.]]))
    with pytest.raises(AssertionError):
        peaceman_WI(model, [xy], rw=.01)
