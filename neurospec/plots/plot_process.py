
import numpy as np
import matplotlib.pyplot as plt

def plot_process(f, psd_original, initial_ap, flattened, peaks, fitted):

    fig = plt.figure(figsize=(13, 8))

    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1], hspace=0.35, wspace=0.25)

    ax1 = fig.add_subplot(gs[0, :])

    ax1.plot(f, psd_original, label="Original PSD", color="black")

    ax1.plot(f, initial_ap, label="Initial aperiodic fit", color="red", linestyle="--")

    ax1.set_title("Initial Aperiodic Estimation")
    ax1.set_xlabel("Frequency (Hz)")
    ax1.set_ylabel("Power")
    ax1.grid(alpha=0.3)
    ax1.legend()

    # Combine legends
    lines1, labels1 = ax1.get_legend_handles_labels()

    ax1.legend(lines1, labels1, loc="upper right")

    ax2 = fig.add_subplot(gs[1, 0])

    ax2.plot(f, flattened, label="Flattened PSD", color="black", alpha=0.6)

    periodic = np.zeros_like(f, dtype=float)

    for i, peak in enumerate(peaks):

        amplitude = peak[0]
        center = peak[1]
        sd = peak[2]

        gaussian = amplitude * np.exp(-((f - center) ** 2) / (2 * sd ** 2))

        periodic += gaussian

        ax2.plot(f, gaussian, linestyle="--", label=f"Gaussian {i+1} ({center:.2f} Hz)")

    ax2.plot(
        f, periodic,
        color="red",
        linewidth=2,
        label="Combined Gaussian fit"
    )

    ax2.set_title("Periodic Peak Estimation")
    ax2.set_xlabel("Frequency (Hz)")
    ax2.set_ylabel("Power")
    ax2.grid(alpha=0.3)
    ax2.legend(fontsize=8)

    ax3 = fig.add_subplot(gs[1, 1])
    ax3.plot(f, psd_original, label="Original PSD", color="black")

    ax3.plot(f, fitted, label="Final fitted PSD", color="red", linewidth=2)

    ax3.set_title("Final Spectral Reconstruction")
    ax3.set_xlabel("Frequency (Hz)")
    ax3.set_ylabel("Power")
    ax3.grid(alpha=0.3)
    ax3.legend()

    fig.suptitle("NeuroSpec - Spectral Parameterization", fontsize=15, fontweight="bold")

    plt.show(block=False)
