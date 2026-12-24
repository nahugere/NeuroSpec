import numpy as np

def gaussian_peak_identifier(psd, min_v, f):
    con = False
    g = np.zeros([1, 5])

    max_idx = np.argmax(psd)
    global_peak = psd[max_idx]
    c_freq = f[max_idx]

    if global_peak < min_v:
        return con, g

    half_max = global_peak / 2
    left_idx = max_idx

    while left_idx > 0 and half_max <= psd[left_idx-1]:
        left_idx -= 1

    x1 = f[left_idx - 1]
    x2 = f[left_idx]

    y1 = psd[left_idx - 1]
    y2 = psd[left_idx]

    f_left = x1 + (half_max - y1) * (x2 - x1) / (y2 - y1)

    right_idx = max_idx

    while right_idx > 0 and half_max >= psd[right_idx-1]:
        right_idx -= 1

    x1 = f[right_idx]
    x2 = f[right_idx + 1]

    y1 = psd[right_idx]
    y2 = psd[right_idx + 1]

    f_right = x1 + (half_max - y1) * (x2 - x1) / (y2 - y1)

    left_width = c_freq - f_left
    right_width = f_right - c_freq

    sd = min(left_idx, right_width) / np.sqrt(2 * np.log10(2))
    return True, [global_peak, c_freq, sd, f_left, f_right]
