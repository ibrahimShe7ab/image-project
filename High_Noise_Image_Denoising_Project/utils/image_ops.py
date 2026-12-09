import numpy as np
from PIL import Image

def to_grayscale(image):
    if isinstance(image, Image.Image):
        return np.asarray(image.convert("L"), dtype=np.uint8)
    a = np.asarray(image)
    if a.ndim == 3:
        if a.shape[2] == 4:
            a = a[:, :, :3]
        a = np.dot(a[..., :3], [0.299, 0.587, 0.114])
    return np.clip(a, 0, 255).astype(np.uint8)

def add_salt_pepper_noise(image, amount=0.5, seed=42):
    if not 0 <= amount <= 1:
        raise ValueError("Noise amount must be between 0 and 1.")
    rng = np.random.default_rng(seed)
    noisy = np.asarray(image, dtype=np.uint8).copy()
    mask = rng.random(noisy.shape)
    noisy[mask < amount / 2] = 0
    noisy[(mask >= amount / 2) & (mask < amount)] = 255
    return noisy
