import numpy as np
import pytest

@pytest.fixture
def frequencies():
    return np.arange(1, 40.5, 0.5)

@pytest.fixture
def true_aperiodic(frequencies):
    b = 2.0
    chi = 1.5
    return np.array(b - chi * np.log10(frequencies))

@pytest.fixture
def params():
    max_p = 10
    min_v = 0.1
    return max_p, min_v