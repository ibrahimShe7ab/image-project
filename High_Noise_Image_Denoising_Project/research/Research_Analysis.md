# Research Analysis

## Selected paper
Ning Cao and Yupu Liu (2024), “High-Noise Grayscale Image Denoising Using an Improved Median Filter for the Adaptive Selection of a Threshold”, *Applied Sciences*, 14(2), 635.
DOI: https://doi.org/10.3390/app14020635

## Problem
High-density salt-and-pepper noise creates isolated black and white pixels. A fixed-size median filter can remove impulses but may blur details or fail when most values in a neighborhood are corrupted.

## Baseline: Adaptive Median Filter
The adaptive median procedure expands an odd-sized window (typically 3×3, 5×5, 7×7) until its median is not an impulse-like minimum or maximum. It then preserves the center pixel if it is between the local minimum and maximum; otherwise it replaces it with the local median.

## Paper method: TSETMF
The paper proposes a two-dimensional maximum-Shannon-entropy threshold and a two-stage local decision:
1. Start with a 3×3 neighborhood.
2. Compute a local center-to-neighborhood difference statistic.
3. If suspected corruption remains, expand to 5×5.
4. Re-evaluate and, when still classified as noisy, replace with the 5×5 median.
5. Feed the replacement recursively into subsequent processing.

The paper's full-text algorithm description is at Section 3.2–3.3 of the official article.

## Reproduction note
This project is a paper-guided Python reproduction, not the authors' official MATLAB source. The article's threshold description combines an entropy-derived gray-level threshold with a mean absolute-difference statistic. The implementation therefore documents a scaling calibration (0.10) to put the entropy threshold on the local-difference scale. This is an engineering interpretation and must be disclosed in the presentation.

## Reproducible sample run
A deterministic synthetic 96×96 grayscale test image was corrupted with 50% salt-and-pepper noise (seed 42). Results from the current local implementation:

| Method | PSNR (dB) | SSIM | Processing time (s) |
|---|---:|---:|---:|
| Adaptive Median | 23.769 | 0.9159 | 0.1184 |
| TSETMF | 15.113 | 0.7350 | 0.2125 |

These values are from this project's synthetic demonstration image only. They are not the values reported by Cao & Liu and should not be generalized to other images.