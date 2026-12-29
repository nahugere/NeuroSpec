from neurospec.neurospec import NeuroSpec
from data.synthdata import GenData, SynthData
import numpy as np

## Start by describing the frequency
f = np.linspace(1,40,80)

## This generate a test data with an aperiodic signal of
## 2 - 1.5 * log(f) and two Gaussian signals with center frequencies
## around 10 and 20, and s.d. of 1.5 and 2.5 respectively.
y = SynthData(f).test_data()

## The Run function performs the entire fitting process
n = NeuroSpec(f, y, 10, 0.01)
fit = n.run()
