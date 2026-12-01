import cv2
import numpy as np


def extract_object_counting_feature(
    frame: np.ndarray,
    tracks: dict[int, dict[str, object]],
    line_start: tuple[int, int] = (880, 61),
    line_end: tuple[int, int] = (880, 666),
    line_tolerance: float = 10.0,
) -> tuple[np.ndarray, dict[int, dict[str, object]]]:
    """Draw the counting line and mark a track counted when its centroid touches it."""
    cv2.line(frame, line_start, line_end, (0, 255, 255), 2)
    x1, y1 = line_start
    x2, y2 = line_end
    length = float(np.hypot(x2 - x1, y2 - y1))
    for track in tracks.values():
        if track.get("counted") or track.get("centroid") is None:
            continue
        px, py = track["centroid"]
        if length == 0:
            distance = float(np.hypot(px - x1, py - y1))
        else:
            projection = np.clip(((px-x1)*(x2-x1)+(py-y1)*(y2-y1))/length**2, 0, 1)
            distance = float(np.hypot(px-(x1+projection*(x2-x1)), py-(y1+projection*(y2-y1))))
        if distance <= line_tolerance:
            track["counted"] = True
    return frame, tracks
