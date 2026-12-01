import cv2
import numpy as np


def feature_extraction(
    frame: np.ndarray,
    masks: dict[str, np.ndarray],
    min_area: float = 100.0,
    frame_number: int = 0,
    small_area_ratio: float = 0.01,
    large_area_ratio: float = 0.05,
) -> dict[int, dict[str, object]]:
    """Extract contour geometry and product features from color masks."""
    if not isinstance(frame, np.ndarray) or frame.size == 0:
        raise ValueError("frame must be a non-empty NumPy array")
    if not 0 <= small_area_ratio < large_area_ratio <= 1:
        raise ValueError("area ratios must satisfy 0 <= small < large <= 1")

    frame_area = frame.shape[0] * frame.shape[1]
    detections: dict[int, dict[str, object]] = {}
    for color, mask in masks.items():
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for contour in contours:
            area = cv2.contourArea(contour)
            if area < min_area:
                continue
            moments = cv2.moments(contour)
            if moments["m00"] == 0:
                continue
            x, y, width, height = cv2.boundingRect(contour)
            centroid = (int(moments["m10"] / moments["m00"]), int(moments["m01"] / moments["m00"]))
            perimeter = cv2.arcLength(contour, True)
            polygon = cv2.approxPolyDP(contour, 0.04 * perimeter, True)
            circularity = 4 * np.pi * area / perimeter**2 if perimeter else 0
            if len(polygon) == 3:
                shape = "triangle"
            elif len(polygon) == 4:
                shape = "square" if 0.8 <= width / height <= 1.2 else "rectangle"
            elif circularity >= 0.80:
                shape = "circle"
            else:
                shape = "other"

            ratio = area / frame_area
            size = "small" if ratio < small_area_ratio else "medium" if ratio < large_area_ratio else "large"
            detections[len(detections) + 1] = {
                "bbox": (x, y, width, height), "centroid": centroid,
                "color": color, "shape": shape, "size": size, "area": area,
                "frames": [frame_number], "counted": False, "status": "PASS",
                "contour": contour,
            }
    return detections
