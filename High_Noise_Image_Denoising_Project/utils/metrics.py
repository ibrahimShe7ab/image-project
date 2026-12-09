import numpy as np
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

def calculate_metrics(reference, result):
    """Reference-based metrics. Only call when a clean reference exists."""
    ref = np.asarray(reference, dtype=np.uint8)
    out = np.asarray(result, dtype=np.uint8)
    return {
        "PSNR (dB)": float(peak_signal_noise_ratio(ref, out, data_range=255)),
        "SSIM": float(structural_similarity(ref, out, data_range=255))
    }
