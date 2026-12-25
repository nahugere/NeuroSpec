import numpy as np
import matplotlib.pyplot as plt
from data.synthdata import GenData
from neurospec.neurospec import NeuroSpec
from neurospec.gaussian_peak_identifier import gaussian_peak_identifier
from data.synthdata import SynthData

f = np.linspace(1,40,80)
y = SynthData(f).test_data()
tt = GenData().generate_periodic(f, 0.95, 10, 1.5) + GenData().generate_periodic(f, 1.5, 20, 3.5)

# plt.plot(f, tt)
# plt.show()

# for i in range(0, 2):
#     c, g = gaussian_peak_identifier(tt, 0.5, f)
#     tt = tt - GenData().generate_periodic(f, g[0], g[1], g[2])
#     print(g)

# plt.plot(f, tt)
# plt.show()

n = NeuroSpec(f, y, 10, 0.01)
ff = n.run()