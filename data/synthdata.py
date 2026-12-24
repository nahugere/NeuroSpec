import numpy as np
import random
from matplotlib import pyplot as plt

class GenData:

    def generate_periodic(self, f, a, c, sd):
        p = a * np.exp( -((f - c)**2)/(2 * (sd)**2) )
        return p

    def generate_aperiodic(self, f, b, chi):
        a = b + chi * np.log10(f)
        return a

    def generate_noise(self, f, a, x, y):
        n = [ a * random.uniform(x, y) for i in f ]
        return n

class SynthData:

    def __init__(self, f):
        self.f = f

    def test_data(self):
        g = GenData()
        return (g.generate_aperiodic(self.f, 2, -1.5) +
                g.generate_periodic(self.f, 0.8, 10, 1.5) +
                g.generate_periodic(self.f, 0.4, 20, 2.5) +
                g.generate_noise(self.f, 0.02, 0, 1))