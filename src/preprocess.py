import cv2
import numpy as np


def preprocess(image: np.ndarray, kernel_size: int = 5) -> np.ndarray:
    """Reduce image noise with a Gaussian blur."""
    if not isinstance(image, np.ndarray) or image.size == 0:
        raise ValueError("image must be a non-empty NumPy array")
    if kernel_size < 1 or kernel_size % 2 == 0:
        raise ValueError("kernel_size must be a positive odd integer")
    return cv2.GaussianBlur(image, (kernel_size, kernel_size), sigmaX=0)
