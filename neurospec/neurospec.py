"""
Spectral parameterization into aperiodic and periodic (Gaussian) components.

A simplified reimplementation of the algorithm described in:

Donoghue, T., Haller, M., Peterson, E. J., Varma, P., Sebastian, P., Gao, R., Noto, T., Lara, A. H., Wallis, J. D., Knight, R. T., Shestyuk, A., & Voytek, B. (2020).
Parameterizing neural power spectra into periodic and aperiodic components. Nature Neuroscience, 23(12), 1655–1665.
https://doi.org/10.1038/s41593-020-00744-x

"""

from data.synthdata import GenData
from neurospec.gaussian_peak_identifier import gaussian_peak_identifier
from neurospec.plots.errors import visualize_errors
from neurospec.plots.plot_process import plot_process
import numpy as np
import matplotlib.pyplot as plt

class NeuroSpec:

    def __init__(self, f, psd, max_p, min_v):
        self.f = np.asarray(f).flatten()
        self.psd_original = np.asarray(psd).flatten().copy()

        self.max_p = max_p
        self.min_v = min_v

        self.peaks = []
        self.ap = None
        self.fitted = None

    def ap_fit(self, f, psd):
        """Fit a line to the given points, return the curve over self.f."""
        slope, intercept = np.polyfit(np.log10(f), psd, 1)
        return GenData().generate_aperiodic(self.f, intercept, slope)

    def aperiodic_estimation(self, psd=None, pct=2.5):
        if psd is None:
            psd = self.psd_original.copy()

        fp_fit = self.ap_fit(self.f, psd)
        flat = np.clip(psd - fp_fit, 0, None)
        mask = flat <= np.percentile(flat, pct)

        if mask.sum() >= 5:
            return self.ap_fit(self.f[mask], psd[mask])

        return fp_fit

    def gaussian_peaks(self, psd=None):
        if psd is None:
            psd = self.psd_original.copy()
       
        residual = psd.copy()
        peaks = []

        for i in range(self.max_p):

            con, gauss = gaussian_peak_identifier(residual, self.min_v, self.f)

            if not con:
                break

            amplitude = gauss[0]
            center = gauss[1]
            sd = gauss[2]

            peaks.append(gauss)
            gp = GenData().generate_periodic(self.f, amplitude, center, sd)
            residual -= gp

        self.peaks = peaks
        return peaks

    def construct_fit(self):
        periodic = np.zeros_like(self.psd_original)

        for peak in self.peaks:

            amplitude = peak[0]
            center = peak[1]
            sd = peak[2]

            periodic += GenData().generate_periodic(self.f, amplitude, center, sd)

        aperiodic_residual = self.psd_original - periodic
        self.ap = self.aperiodic_estimation(aperiodic_residual)
        self.fitted = self.ap + periodic
        return self.fitted

    def run_tests(self):
        R = np.corrcoef(self.psd_original, self.fitted)[0, 1]
        self.R2 = R ** 2
        self.MAE = np.mean(np.abs(self.psd_original - self.fitted))
        print("R²:", self.R2)
        print("MAE:", self.MAE)

    def run(self, plot=True):

        # Initial aperiodic estimate
        initial_ap = self.aperiodic_estimation()

        # Flatten original PSD
        flattened = self.psd_original - initial_ap

        # Detect Gaussian peaks
        peaks = self.gaussian_peaks(flattened)

        print("\nDetected peaks:")
        for peak in peaks:
            print(
                f"Amplitude: {peak[0]:.4f}, "
                f"Center: {peak[1]:.4f}, "
                f"SD: {peak[2]:.4f}"
            )

        # Construct final model
        self.fitted = self.construct_fit()

        # Evaluate
        self.run_tests()

        # Plot
        if plot:
            plot_process(self.f, self.psd_original, initial_ap, flattened, peaks, self.fitted)
            visualize_errors(self.f, self.psd_original, self.fitted)
            plt.show()