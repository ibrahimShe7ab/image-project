import io, time
import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
from algorithms.adaptive_median import adaptive_median_filter
from algorithms.tsetmf import tsetmf_filter
from utils.image_ops import to_grayscale, add_salt_pepper_noise
from utils.metrics import calculate_metrics

st.set_page_config(page_title="High-Noise Image Denoising", page_icon="🖼️", layout="wide")
st.title("High-Noise Image Denoising")
st.caption("Adaptive Median Filter vs. TSETMF | Cao & Liu (2024)")

with st.sidebar:
    st.header("Processing settings")
    mode = st.radio("Input type", ["Clean image + add noise", "Already noisy image"])
    density = st.slider("Salt-and-pepper noise density", 0.05, 0.95, 0.50, 0.05,
                        disabled=(mode == "Already noisy image"))
    seed = st.number_input("Random seed", min_value=0, max_value=999999, value=42, step=1)
    max_window = st.select_slider("Adaptive Median maximum window", options=[3,5,7,9], value=7)
    run = st.button("Run both algorithms", type="primary", use_container_width=True)

uploaded = st.file_uploader("Upload a grayscale or color image", type=["png","jpg","jpeg","bmp","tif","tiff"])
if uploaded is None:
    st.info("Upload an image to begin. For valid PSNR/SSIM, choose 'Clean image + add noise' so the app retains the clean reference.")
    st.stop()

try:
    original = to_grayscale(Image.open(uploaded))
except Exception as exc:
    st.error(f"Could not read this image: {exc}")
    st.stop()

if original.shape[0] < 7 or original.shape[1] < 7:
    st.error("Image is too small. Please upload an image at least 7 × 7 pixels.")
    st.stop()

if mode == "Clean image + add noise":
    noisy = add_salt_pepper_noise(original, float(density), int(seed))
    reference = original
else:
    noisy = original.copy()
    reference = None

st.subheader("Input")
c1, c2 = st.columns(2)
with c1:
    st.image(original, caption="Uploaded image converted to grayscale", use_container_width=True)
with c2:
    st.image(noisy, caption="Image sent to filters", use_container_width=True)

if run:
    with st.spinner("Processing both algorithms..."):
        t0 = time.perf_counter()
        adaptive = adaptive_median_filter(noisy, max_window=int(max_window))
        adaptive_time = time.perf_counter() - t0

        t0 = time.perf_counter()
        tsetmf = tsetmf_filter(noisy)
        tsetmf_time = time.perf_counter() - t0

    st.session_state["results"] = (noisy, adaptive, tsetmf, reference, adaptive_time, tsetmf_time)

if "results" in st.session_state:
    noisy, adaptive, tsetmf, reference, adaptive_time, tsetmf_time = st.session_state["results"]
    st.subheader("Processing results")
    a, b, c = st.columns(3)
    a.image(noisy, caption="Noisy input", use_container_width=True)
    b.image(adaptive, caption="Adaptive Median", use_container_width=True)
    c.image(tsetmf, caption="TSETMF (paper-guided)", use_container_width=True)

    rows = [
        {"Algorithm":"Adaptive Median", "Processing time (s)":round(adaptive_time,4)},
        {"Algorithm":"TSETMF", "Processing time (s)":round(tsetmf_time,4)}
    ]
    if reference is not None:
        ma = calculate_metrics(reference, adaptive)
        mt = calculate_metrics(reference, tsetmf)
        rows[0].update(ma); rows[1].update(mt)
        st.caption("PSNR and SSIM are calculated against the clean uploaded reference image.")
    else:
        st.warning("No clean reference was supplied. PSNR/SSIM are omitted to avoid misleading reference-based scores.")

    st.subheader("Evaluation")
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    def png_bytes(arr):
        buf = io.BytesIO()
        Image.fromarray(arr).save(buf, format="PNG")
        return buf.getvalue()

    d1, d2 = st.columns(2)
    d1.download_button("Download Adaptive Median result", png_bytes(adaptive), "adaptive_median.png", "image/png")
    d2.download_button("Download TSETMF result", png_bytes(tsetmf), "tsetmf.png", "image/png")
    st.download_button("Download noisy input", png_bytes(noisy), "noisy_input.png", "image/png")

st.divider()
st.markdown("**Research reference:** Cao, N. & Liu, Y. (2024), *High-Noise Grayscale Image Denoising Using an Improved Median Filter for the Adaptive Selection of a Threshold*, Applied Sciences, 14(2), 635. [Official paper](https://doi.org/10.3390/app14020635).")
st.caption("Research reproduction note: this is a Python implementation based on the published algorithm description. The paper's original MATLAB code was not supplied; see README for implementation assumptions.")
