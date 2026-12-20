"""Check plotted positions without comparing rendered images."""

import matplotlib.pyplot as plt
import numpy as np
import pytest

from minires import ResSim, plotting


@pytest.mark.parametrize("coords, expected", [
    ("absolute", (7, 4.5)),
    ("relative", (0.875, 0.5)),
    ("indices", (3.5, 1.5)),
])
def test_max_marker_at_cell_centre(monkeypatch, coords, expected):
    monkeypatch.setattr(plotting, "coord_type", coords)
    model = ResSim(Nx=4, Ny=3, Lx=8, Ly=9)
    field = np.zeros(model.shape)
    field[3, 1] = 1
    fig, ax = plt.subplots()
    try:
        model.plt_field(ax, field, argmax=True, colorbar=False, finalize=False)
        markers = [line for line in ax.lines if line.get_label() == "max"]
        assert markers
        for marker in markers:
            np.testing.assert_allclose(marker.get_xydata()[0], expected)
    finally:
        plt.close(fig)
