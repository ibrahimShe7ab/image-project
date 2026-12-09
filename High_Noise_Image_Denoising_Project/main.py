import argparse
import time
from pathlib import Path
import numpy as np
from PIL import Image
from algorithms.adaptive_median import adaptive_median_filter
from algorithms.tsetmf import tsetmf_filter
from utils.image_ops import to_grayscale, add_salt_pepper_noise
from utils.metrics import calculate_metrics
from utils.visualization import save_comparison

def main():
    parser = argparse.ArgumentParser(description="Compare Adaptive Median and TSETMF.")
    parser.add_argument("image", help="Input image path")
    parser.add_argument("--noise", type=float, default=0.5, help="Synthetic salt-pepper density (0..1)")
    parser.add_argument("--already-noisy", action="store_true", help="Treat input as noisy; do not add noise")
    parser.add_argument("--out", default="results", help="Output directory")
    args = parser.parse_args()

    outdir = Path(args.out); outdir.mkdir(parents=True, exist_ok=True)
    clean_or_noisy = to_grayscale(Image.open(args.image))
    noisy = clean_or_noisy if args.already_noisy else add_salt_pepper_noise(clean_or_noisy, args.noise)

    t0 = time.perf_counter(); adaptive = adaptive_median_filter(noisy); adaptive_time = time.perf_counter()-t0
    t0 = time.perf_counter(); tsetmf = tsetmf_filter(noisy); tsetmf_time = time.perf_counter()-t0

    Image.fromarray(noisy).save(outdir / "noisy.png")
    Image.fromarray(adaptive).save(outdir / "adaptive_median.png")
    Image.fromarray(tsetmf).save(outdir / "tsetmf.png")
    save_comparison([noisy, adaptive, tsetmf],
                    ["Input / Noisy", "Adaptive Median", "TSETMF"],
                    outdir / "comparison.png")

    print(f"Adaptive Median: {adaptive_time:.3f} s")
    print(f"TSETMF: {tsetmf_time:.3f} s")
    if not args.already_noisy:
        print("Adaptive metrics:", calculate_metrics(clean_or_noisy, adaptive))
        print("TSETMF metrics:", calculate_metrics(clean_or_noisy, tsetmf))
    else:
        print("Reference metrics skipped: original clean image was not supplied.")
    print(f"Results saved in: {outdir.resolve()}")

if __name__ == "__main__":
    main()
