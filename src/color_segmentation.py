import cv2
import numpy as np


def color_segmentation(
    image: np.ndarray, kernel_size: int = 5, iterations: int = 1
) -> dict[str, np.ndarray]:
    """Return cleaned binary masks for red, green, and yellow in an RGB image."""
    if not isinstance(image, np.ndarray) or image.size == 0:
        raise ValueError("image must be a non-empty NumPy array")
    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError("image must have shape (height, width, 3) in RGB order")
    if kernel_size < 1 or kernel_size % 2 == 0:
        raise ValueError("kernel_size must be a positive odd integer")
    if iterations < 1:
        raise ValueError("iterations must be a positive integer")

    hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
    red_low = cv2.inRange(hsv, np.array([0, 80, 50]), np.array([10, 255, 255]))
    red_high = cv2.inRange(hsv, np.array([170, 80, 50]), np.array([179, 255, 255]))
    masks = {
        "red": cv2.bitwise_or(red_low, red_high),
        "green": cv2.inRange(hsv, np.array([36, 50, 40]), np.array([84, 255, 255])),
        "yellow": cv2.inRange(hsv, np.array([20, 80, 50]), np.array([35, 255, 255])),
    }
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size))
    return {
        color: cv2.morphologyEx(
            cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=iterations),
            cv2.MORPH_CLOSE,
            kernel,
            iterations=iterations,
        )
        for color, mask in masks.items()
    }
