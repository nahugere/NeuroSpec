from neurospec.neurospec import NeuroSpec
from tests.helpers.synthdata import GenData
from tests.conftest import frequencies, params, true_aperiodic
import numpy as np
import pytest

gendata = GenData()
# frequencies = np.arange(1, 40.5, 0.5)

def test_two_peaks(frequencies, true_aperiodic, params):
    y = true_aperiodic.copy()
    y += gendata.generate_periodic(frequencies, 0.8, 10, 1.5)
    y += gendata.generate_periodic(frequencies, 0.4, 22, 2)
    y += gendata.generate_noise(frequencies, 0.02, 0, 1)

    mp, mv = params

    ns = NeuroSpec(frequencies, y, mp, mv)
    fit = ns.run(plot=False)

    assert ns.R2 >= 0.95
    assert ns.MAE <= 0.1

def test_single_peak(frequencies, true_aperiodic, params):
    y = true_aperiodic.copy()
    y += gendata.generate_periodic(frequencies, 0.8, 10, 1.5)
    y += gendata.generate_noise(frequencies, 0.02, 0, 1)

    mp, mv = params

    ns = NeuroSpec(frequencies, y, mp, mv)
    fit = ns.run(plot=False)

    assert ns.R2 >= 0.95
    assert ns.MAE <= 0.1

def test_weak_peak(frequencies, true_aperiodic, params):
    y = true_aperiodic.copy()
    y += gendata.generate_periodic(frequencies, 0.12, 10, 1.5)
    y += gendata.generate_noise(frequencies, 0.02, 0, 1)

    mp, mv = params

    ns = NeuroSpec(frequencies, y, mp, mv)
    fit = ns.run(plot=False)

    assert ns.R2 >= 0.95
    assert ns.MAE <= 0.1

def test_overlapping(frequencies, true_aperiodic, params):
    y = true_aperiodic.copy()
    y += gendata.generate_periodic(frequencies, 0.8, 10, 1.5)
    y += gendata.generate_periodic(frequencies, 0.8, 15, 4)
    y += gendata.generate_noise(frequencies, 0.02, 0, 1)

    mp, mv = params

    ns = NeuroSpec(frequencies, y, mp, mv)
    fit = ns.run(plot=False)

    assert ns.R2 >= 0.95
    assert ns.MAE <= 0.1

def test_strong_noise(frequencies, true_aperiodic, params):
    y = true_aperiodic.copy()
    y += gendata.generate_periodic(frequencies, 0.8, 10, 1.5)
    y += gendata.generate_periodic(frequencies, 0.4, 15, 4)
    y += gendata.generate_noise(frequencies, 0.2, 0, 1)

    mp, mv = params

    ns = NeuroSpec(frequencies, y, mp, mv)
    fit = ns.run(plot=False)

    assert ns.R2 >= 0.95
    assert ns.MAE <= 0.1