"""Coordinate conversion at the edges of the physical domain."""

import numpy as np
import pytest

from minires.grid import Grid2D


@pytest.mark.parametrize("dtype", [np.float32, np.float64])
def test_xy2sub_corners(dtype):
    grid = Grid2D(Lx=2, Ly=3, Nx=4, Ny=5)
    x = np.array([0, grid.Lx], dtype=dtype)
    y = np.array([grid.Ly, 0], dtype=dtype)
    np.testing.assert_array_equal(grid.xy2sub(x, y), [[0, 3], [4, 0]])
