
import numpy as np
import matplotlib.pyplot as plt


def visualize_errors(f, psd_original, fitted):

    # Calculate residuals
    residual = psd_original - fitted

    # Performance metrics
    R = np.corrcoef(psd_original, fitted)[0, 1]
    R2 = R ** 2

    MAE = np.mean(np.abs(residual))
    RMSE = np.sqrt(np.mean(residual ** 2))
    mean_error = np.mean(residual)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

    ax1.plot(f, residual, color="blue", linewidth=1)

    ax1.axhline(0, color="red", linestyle="--", label="Zero error")

    ax1.fill_between(f, residual, 0, alpha=0.2)

    ax1.set_title("Residual Error")
    ax1.set_xlabel("Frequency (Hz)")
    ax1.set_ylabel("Original - Fitted Power")
    ax1.grid(alpha=0.3)
    ax1.legend()

    ax2.hist(residual, bins=30, edgecolor="black", alpha=0.7)

    ax2.axvline(0, color="red", linestyle="--", label="Zero error")

    ax2.set_title("Residual Distribution")
    ax2.set_xlabel("Residual Power")
    ax2.set_ylabel("Frequency")
    ax2.grid(alpha=0.3)
    ax2.legend()

    metrics = (
        f"R²: {R2:.5f}\n"
        f"MAE: {MAE:.5f}\n"
        f"RMSE: {RMSE:.5f}\n"
        f"Mean Error: {mean_error:.5f}"
    )

    fig.text(0.5, -0.03, metrics,
        ha="center",
        fontsize=10,
        bbox=dict(
            facecolor="lightgray",
            alpha=0.4,
            boxstyle="round"
        )
    )

    fig.suptitle("NeuroSpec - Model Evaluation", fontsize=14, fontweight="bold")

    plt.tight_layout()
    plt.show(block=False)

    return {
        "R2": R2,
        "MAE": MAE,
        "RMSE": RMSE,
        "mean_error": mean_error
    }
