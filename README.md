# High-Noise Image Denoising

A Python project that compares two image denoising algorithms for removing Salt-and-Pepper noise from grayscale images.

## Algorithms
1. **Adaptive Median Filter:** Uses adaptive window sizes to detect and remove noisy pixels.
2. **TSETMF:** An improved median filtering approach based on entropy-based threshold selection, inspired by the 2024 research paper.

## Features
- Upload grayscale images.
- Add Salt-and-Pepper noise with adjustable density.
- Apply both algorithms.
- Compare processing time, PSNR, and SSIM.
- View and download output images.

## Requirements
- Python 3
- NumPy
- SciPy
- Pillow
- Streamlit
- scikit-image
- Matplotlib

 
## Research Paper

Cao, N., & Liu, Y. (2024).  
*High-Noise Grayscale Image Denoising Using an Improved Median Filter for the Adaptive Selection of a Threshold.*

[Read the Research Paper](https://doi.org/10.3390/app14020635)

## Project Goal

To study and compare traditional and improved median filtering techniques for removing high-density noise while preserving image details.


<img width="2472" height="1480" alt="image" src="https://github.com/user-attachments/assets/eeda1219-82c4-4c99-852b-ece2af73fd45" />
