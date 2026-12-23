import numpy as np
import random

class SynthData:

    def generate_periodic(self, f, a, c, sd):
        p = a * np.exp( -((f - c)**2)/(2 * (sd)**2) )
        return p

    def generate_aperiodic(self, f, b, chi):
        a = b + chi * np.log10(f)
        return a

    def generate_noise(self, a, f, x, y):
        n = [ a * random.uniform(x, y) for i in f ]