
import numpy as np
import matplotlib.pyplot as plt

from data.synthdata import GenData
from neurospec.gaussian_peak_identifier import gaussian_peak_identifier


class NeuroSpec:

    def __init__(self, f, psd, max_p, min_v):
        self.f = np.asarray(f).flatten()
        self.psd_original = np.asarray(psd).flatten().copy()

        self.max_p = max_p
        self.min_v = min_v

        self.peaks = []
        self.ap = None
        self.fitted = None

    def aperiodic_estimation(self, psd=None):
        if psd is None:
            psd = self.psd_original.copy()
        
        slope, intercept = np.polyfit(np.log10(self.f), psd, 1)
        return GenData().generate_aperiodic(self.f, intercept, slope)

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
        R2 = R ** 2
        MAE = np.mean(np.abs(self.psd_original - self.fitted))
        print("R²:", R2)
        print("MAE:", MAE)

    def run(self):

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
        fitted = self.construct_fit()

        # Evaluate
        self.run_tests()

        # Plot
        fig, ax = plt.subplots(figsize=(10, 5))

        ax.plot(
            self.f, self.psd_original,
            label="Original PSD"
        )

        ax.plot(
            self.f, self.ap,
            label="Aperiodic component"
        )

        ax.plot(
            self.f, fitted,
            label="Final fit",
            linewidth=2
        )

        ax.set_xlabel("Frequency (Hz)")
        ax.set_ylabel("Power")
        ax.set_title("NeuroSpec")

        ax.legend()
        ax.grid()

        plt.show()

        return fitted
