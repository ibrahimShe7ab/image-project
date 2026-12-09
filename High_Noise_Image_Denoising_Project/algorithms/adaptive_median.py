import numpy as np
from scipy.ndimage import median_filter

def adaptive_median_filter(image, max_window=7):
    """Standard adaptive median filter for salt-and-pepper noise.

    Window sizes are 3, 5, ... max_window. For each pixel:
    Stage A: if min < median < max, go to Stage B; otherwise enlarge window.
    Stage B: if min < center < max, preserve center; otherwise replace by median.
    """
    if max_window < 3 or max_window % 2 == 0:
        raise ValueError("max_window must be an odd integer >= 3")
    src = np.asarray(image, dtype=np.uint8)
    h, w = src.shape
    pad = max_window // 2
    padded = np.pad(src, pad, mode="reflect")
    out = src.copy()

    for y in range(h):
        for x in range(w):
            zxy = int(src[y, x])
            chosen = zxy
            for size in range(3, max_window + 1, 2):
                r = size // 2
                win = padded[y + pad-r:y + pad+r+1, x + pad-r:x + pad+r+1]
                zmin = int(win.min())
                zmax = int(win.max())
                zmed = int(np.median(win))
                # Stage A
                if zmin < zmed < zmax:
                    # Stage B
                    chosen = zxy if zmin < zxy < zmax else zmed
                    break
                chosen = zmed
            out[y, x] = chosen
    return out
