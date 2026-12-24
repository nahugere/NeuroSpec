import numpy as np
import matplotlib.pyplot as plt
from data.synthdata import GenData
from neurospec.gaussian_peak_identifier import gaussian_peak_identifier

class NeuroSpec:

    peaks = []
    psd_original = None

    def __init__(self, f, psd, max_p, min_v):
        self.f = f
        self.psd = psd
        self.psd_original = psd
        self.max_p = max_p
        self.min_v = min_v

    def aperiodic_estimation(self):
        slope, intercept = np.polyfit(np.log10(self.f), self.psd, 1)
        ap = GenData.generate_aperiodic(self.f, intercept, slope)
        self.PSD -= ap
        return ap

    def gaussian_peaks(self, psd=None):
        if psd:
            self.psd = psd
        for i in range(0, self.max_p):
            con, gauss = gaussian_peak_identifier(self.psd, self.min_v, self.f)
            self.peaks.append(gauss)
            if not con:
                break
            gp = GenData.generate_periodic(self.f, gauss[0], gauss[1], gauss[2])
            self.psd -= gp
        return self.peaks

    def construct_fit(self, peaks=None):
        if peaks:
            self.peaks = peaks
        slope, intercept = np.polyfit(np.log10(self.f), self.psd, 1)
        fitted = GenData.generate_aperiodic(self.f, intercept, slope)

        for i in range(0, len(self.peaks)):
            fitted += GenData.generate_periodic(self.f, self.peaks[i][0], self.peaks[i][1], self.peaks[i][2])

        return fitted

    def run_tests(self, final_fit):
        R = np.corrcoef(self.psd, final_fit)[0, 1]
        R2 = R ** 2

        MAE = np.mean(np.abs(self.psd - final_fit))

    def run(self):
        ap = self.aperiodic_estimation()
        peaks = self.gaussian_peaks(self.psd - ap)
        fitted = self.construct_fit(peaks)
        
