# High-Noise Image Denoising
## Adaptive Median Filter vs. TSETMF

A CPU-oriented Python project for comparing a standard Adaptive Median Filter with a paper-guided implementation of TSETMF for grayscale salt-and-pepper noise.

### Research paper

Ning Cao and Yupu Liu (2024), "High-Noise Grayscale Image Denoising Using an Improved Median Filter for the Adaptive Selection of a Threshold", *Applied Sciences*, 14(2), 635.

- DOI: https://doi.org/10.3390/app14020635
- Official open-access article: https://www.mdpi.com/2076-3417/14/2/635

### Features

- Upload PNG/JPG/BMP/TIFF images.
- Convert input to grayscale.
- Add reproducible synthetic salt-and-pepper noise (when starting from a clean image).
- Run Adaptive Median and TSETMF.
- View side-by-side results.
- Calculate PSNR and SSIM only when a clean reference image is available.
- Measure processing time and download output images.
- Run either a Streamlit GUI or a command-line pipeline.

### Ubuntu installation

```bash
cd High_Noise_Image_Denoising_Project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Launch the interface

```bash
streamlit run app.py
```

### Run from terminal

For a clean image (the program adds synthetic noise and can calculate reference metrics):

```bash
python main.py path/to/clean_image.png --noise 0.50
```

For an image that is already noisy:

```bash
python main.py path/to/noisy_image.png --already-noisy
```

Outputs are written to `results/`.

### Algorithm notes and scientific honesty

**Adaptive Median:** implemented as the standard two-stage adaptive median procedure. Window sizes grow from 3x3 to the configured maximum odd size.

**TSETMF:** the article describes a 2-D maximum-Shannon-entropy threshold, 3x3 then 5x5 local decisions, mean absolute center-neighbour difference, and recursive replacement. This project implements those described components in Python. The paper does not provide an official Python implementation in this project; therefore this should be described as a *paper-guided reproduction*, not as the authors' original source code. The 2-D entropy threshold is computed from a gray-level/local-mean histogram, using a diagonal scalar threshold for local decisions. Since the article compares the threshold with a mean absolute-difference statistic (different numeric scale), this implementation applies a documented 0.10 calibration factor with a small lower bound. This is an explicit engineering interpretation to make the published procedure executable and repeatable; it is not claimed to be a verbatim reproduction of an unavailable MATLAB implementation.

### Metrics

- PSNR and SSIM are reference-based. They are computed only when the app has the clean image before adding synthetic noise.
- If the user uploads an already-noisy image without its clean counterpart, the app omits PSNR/SSIM rather than reporting misleading numbers.
- Processing time depends on image dimensions and hardware.

### Limitations

- The filters are designed for grayscale salt-and-pepper impulse noise, not general Gaussian noise.
- TSETMF is computationally heavier than simple median filtering.
- The paper's experiments use specific standard grayscale images and MATLAB; results may differ due to implementation details, software, and hardware.
- The app does not claim to reproduce the paper's reported numeric values exactly.

### Project structure

```text
algorithms/
  adaptive_median.py
  tsetmf.py
utils/
  image_ops.py
  metrics.py
  visualization.py
app.py
main.py
requirements.txt
research/Research_Paper_Link.md
```
