import argparse
import csv
from pathlib import Path

import cv2
import numpy as np

from src.color_segmentation import color_segmentation
from src.evaluation_object_detection import evaluation_object_detection
from src.extract_object_counting_feature import extract_object_counting_feature
from src.feature_extraction import feature_extraction
from src.preprocess import preprocess


CSV_FIELDS = [
    "track_id", "frame", "color", "shape", "size", "area",
    "bbox width", "bbox height", "status",
]


def match_tracks(
    detections: dict[int, dict[str, object]],
    previous: dict[int, dict[str, object]],
    next_id: int,
    max_distance: float = 80.0,
) -> tuple[dict[int, dict[str, object]], int]:
    """Assign frame detections stable IDs by nearest same-color centroid."""
    current: dict[int, dict[str, object]] = {}
    used: set[int] = set()
    for detection in detections.values():
        point = detection["centroid"]
        candidates = [
            (float(np.hypot(point[0] - old["centroid"][0], point[1] - old["centroid"][1])), track_id)
            for track_id, old in previous.items()
            if track_id not in used and old["color"] == detection["color"]
        ]
        candidates = [candidate for candidate in candidates if candidate[0] <= max_distance]
        if candidates:
            _, track_id = min(candidates)
            used.add(track_id)
            detection["counted"] = previous[track_id].get("counted", False)
        else:
            track_id = next_id
            next_id += 1
        current[track_id] = detection
    return current, next_id


def main() -> None:
    project_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Colored product detection and counting")
    parser.add_argument("video", nargs="?", default=str(project_dir / "Inputs" / "Input.mp4"))
    parser.add_argument("--csv", default=str(project_dir / "Outputs" / "detections.csv"))
    parser.add_argument(
        "--output-video",
        default=str(project_dir / "Outputs" / "output.mp4"),
        help="Annotated video output path",
    )
    args = parser.parse_args()

    capture = cv2.VideoCapture(args.video)
    if not capture.isOpened():
        raise SystemExit(f"Could not open video: {args.video}")

    csv_path = Path(args.csv)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    video_writer = None
    previous: dict[int, dict[str, object]] = {}
    next_id = 1
    shape_counts = {"circle": 0, "square": 0, "triangle": 0}
    frame_number = 0

    try:
        with csv_path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=CSV_FIELDS)
            writer.writeheader()
            while True:
                ok, bgr_frame = capture.read()
                if not ok:
                    break
                frame_number += 1
                rgb_frame = cv2.cvtColor(bgr_frame, cv2.COLOR_BGR2RGB)

                clean_frame = preprocess(rgb_frame)
                masks = color_segmentation(clean_frame)
                detections = feature_extraction(clean_frame, masks, frame_number=frame_number)
                current, next_id = match_tracks(detections, previous, next_id)
                _, current = extract_object_counting_feature(bgr_frame, current)
                current = evaluation_object_detection(bgr_frame, current, frame_number)

                for track_id, track in current.items():
                    if track["counted"] and not previous.get(track_id, {}).get("counted", False):
                        if track["shape"] in shape_counts:
                            shape_counts[track["shape"]] += 1
                    x, y, width, height = track["bbox"]
                    color = {"red": (0, 0, 255), "green": (0, 255, 0), "yellow": (0, 255, 255)}[track["color"]]
                    cv2.rectangle(bgr_frame, (x, y), (x + width, y + height), color, 2)
                    label = f"ID {track_id} {track['color']} {track['shape']} {track['size']}"
                    cv2.putText(bgr_frame, label, (x, max(20, y - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)
                    writer.writerow({
                        "track_id": track_id, "frame": frame_number,
                        "color": track["color"], "shape": track["shape"],
                        "size": track["size"], "area": round(track["area"], 2),
                        "bbox width": width, "bbox height": height,
                        "status": track["status"],
                    })

                count_text = "  ".join(f"{shape}: {count}" for shape, count in shape_counts.items())
                cv2.putText(bgr_frame, count_text, (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
                if video_writer is None:
                    output_video_path = Path(args.output_video)
                    output_video_path.parent.mkdir(parents=True, exist_ok=True)
                    fps = capture.get(cv2.CAP_PROP_FPS) or 25.0
                    height, width = bgr_frame.shape[:2]
                    video_writer = cv2.VideoWriter(
                        str(output_video_path), cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height)
                    )
                video_writer.write(bgr_frame)

                cv2.imshow("Product tracking", bgr_frame)
                previous = current
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    finally:
        capture.release()
        if video_writer is not None:
            video_writer.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
