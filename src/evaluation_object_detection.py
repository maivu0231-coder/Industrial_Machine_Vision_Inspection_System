import numpy as np


def evaluation_object_detection(
    frame: np.ndarray,
    tracks: dict[int, dict[str, object]],
    frame_number: int,
    valid_sizes: tuple[str, ...] = ("small", "medium", "large"),
    valid_colors: tuple[str, ...] = ("red", "green", "yellow"),
    valid_shapes: tuple[str, ...] = ("circle", "square", "triangle"),
) -> dict[int, dict[str, object]]:
    """Append the frame number and set PASS/FAIL from allowed feature values."""
    if not isinstance(frame, np.ndarray) or frame.size == 0:
        raise ValueError("frame must be a non-empty NumPy array")
    for track in tracks.values():
        frames = track.setdefault("frames", [])
        if not frames or frames[-1] != frame_number:
            frames.append(frame_number)
        valid = (
            track.get("size") in valid_sizes
            and track.get("color") in valid_colors
            and track.get("shape") in valid_shapes
        )
        track["status"] = "PASS" if valid else "FAIL"
    return tracks
