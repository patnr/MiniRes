import numpy as np
import pytest

from minires.geostat import dist_euclid


@pytest.mark.parametrize("dtype", [np.float32, np.float64])
def test_pairwise_distances_preserve_values_and_dtype(dtype):
    points = np.array([[3, 4], [0, 0], [3, 0], [3, 4]], dtype=dtype)
    expected = [[0, 5, 4, 0], [5, 0, 3, 5], [4, 3, 0, 4], [0, 5, 4, 0]]

    distances = dist_euclid(points)

    np.testing.assert_array_equal(distances, expected)
    assert distances.dtype == dtype
