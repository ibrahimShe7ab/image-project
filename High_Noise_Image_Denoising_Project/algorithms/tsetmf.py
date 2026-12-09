
import numpy as np
from scipy.ndimage import uniform_filter


def _two_dimensional_entropy_threshold(image, mean_size=3):
    """
    Calculate a 2D maximum Shannon entropy threshold.

    P0: lower-left region of the 2D histogram.
    P1: upper-right region of the 2D histogram.

    Returns the threshold pair's selected gray-level coordinate.
    """

    a = np.asarray(image, dtype=np.uint8)

    # Calculate local mean image
    local_mean = np.rint(
        uniform_filter(
            a.astype(np.float64),
            size=mean_size,
            mode="reflect"
        )
    ).astype(np.uint8)

    # Build 2D histogram:
    # X = pixel intensity
    # Y = local mean
    hist = np.zeros((256, 256), dtype=np.float64)

    np.add.at(
        hist,
        (a.ravel(), local_mean.ravel()),
        1.0
    )

    total = hist.sum()

    if total == 0:
        return 127.0

    p = hist / total

    # Calculate p * log(p)
    plogp = np.zeros_like(p)

    mask = p > 0
    plogp[mask] = p[mask] * np.log(p[mask])

    # Lower-left cumulative sums
    lower_p = (
        p.cumsum(axis=0)
         .cumsum(axis=1)
    )

    lower_plogp = (
        plogp.cumsum(axis=0)
             .cumsum(axis=1)
    )

    # Upper-right cumulative sums
    upper_p = (
        p[::-1, ::-1]
        .cumsum(axis=0)
        .cumsum(axis=1)[::-1, ::-1]
    )

    upper_plogp = (
        plogp[::-1, ::-1]
        .cumsum(axis=0)
        .cumsum(axis=1)[::-1, ::-1]
    )

    best_score = np.inf
    best_threshold = 127.0

    # Search threshold pairs
    for s in range(0, 254):

        for t in range(s + 1, 255):

            p0 = lower_p[s, t]
            p1 = upper_p[s + 1, t + 1]

            # Ignore empty classes
            if p0 <= 1e-12 or p1 <= 1e-12:
                continue

            q0 = lower_plogp[s, t]
            q1 = upper_plogp[s + 1, t + 1]

            # Shannon entropy of each class
            h0 = np.log(p0) - q0 / p0
            h1 = np.log(p1) - q1 / p1

            # TSETMF criterion used in this implementation
            score = (h0 - h1) ** 2

            if score < best_score:
                best_score = score
                best_threshold = float(t)

    return best_threshold


def tsetmf_filter(image, debug=True):
    """
    Paper-guided TSETMF implementation for grayscale
    salt-and-pepper noise images.

    Processing:
    1. Calculate 2D entropy thresholds.
    2. Test each pixel using a 3x3 neighborhood.
    3. If necessary, test using a 5x5 neighborhood.
    4. Replace suspected noisy pixels with the 5x5 median.
    5. Update the padded image recursively.

    Debug mode prints diagnostic information.
    """

    src = np.asarray(image, dtype=np.uint8)

    if src.ndim != 2:
        raise ValueError(
            "TSETMF expects a grayscale image."
        )

    height, width = src.shape

    if min(height, width) < 5:
        raise ValueError(
            "Image must be at least 5x5 pixels."
        )

    # Work with floating-point values during processing
    work = src.astype(np.float64).copy()

    # Calculate entropy thresholds
    threshold3 = _two_dimensional_entropy_threshold(
        src,
        mean_size=3
    )

    threshold5 = _two_dimensional_entropy_threshold(
        src,
        mean_size=5
    )

    # Diagnostic counters
    passed_stage1 = 0
    passed_stage2 = 0
    replaced_pixels = 0

    # Add 2-pixel padding for 5x5 neighborhoods
    padded = np.pad(
        work,
        2,
        mode="reflect"
    )

    # Raster-order processing
    for y in range(height):

        for x in range(width):

            center = padded[y + 2, x + 2]

            # --------------------------------
            # Stage 1: 3x3 neighborhood
            # --------------------------------

            window3 = padded[
                y + 1:y + 4,
                x + 1:x + 4
            ]

            d3 = (
                np.abs(window3 - center).sum() / 9.0
            )

            if d3 < threshold3:
                passed_stage1 += 1
                continue

            # --------------------------------
            # Stage 2: 5x5 neighborhood
            # --------------------------------

            window5 = padded[
                y:y + 5,
                x:x + 5
            ]

            d5 = (
                np.abs(window5 - center).sum() / 25.0
            )

            if d5 < threshold5:
                passed_stage2 += 1
                continue

            # --------------------------------
            # Replace suspected noisy pixel
            # --------------------------------

            replacement = float(
                np.median(window5)
            )

            # Update current pixel
            work[y, x] = replacement

            # Update padded image for recursive decisions
            padded[y + 2, x + 2] = replacement

            replaced_pixels += 1

    # Convert result to uint8
    result = np.clip(
        np.rint(work),
        0,
        255
    ).astype(np.uint8)

    # --------------------------------
    # Diagnostic information
    # --------------------------------

    if debug:

        total_pixels = height * width

        replacement_ratio = (
            replaced_pixels / total_pixels
        ) * 100.0

        print("\n========== TSETMF DIAGNOSTICS ==========")

        print(
            f"Image size: {width} x {height}"
        )

        print(
            f"Threshold 3x3: {threshold3:.4f}"
        )

        print(
            f"Threshold 5x5: {threshold5:.4f}"
        )

        print(
            f"Stage 1 passed: {passed_stage1}"
        )

        print(
            f"Stage 2 passed: {passed_stage2}"
        )

        print(
            f"Replaced pixels: {replaced_pixels}"
        )

        print(
            f"Replacement ratio: {replacement_ratio:.2f}%"
        )

        print(
            "========================================\n"
        )

    return result

