[English](README.md) | [Tiếng Việt](README.vn.md)

# Industrial_Machine_Vision_Inspection_System

A video processing project for detecting and classifying products based on their color, shape, and size. The program detects contours, assigns simple tracking IDs across frames, marks objects that have crossed the counting line, displays counts by shape, saves annotated videos, and exports detection logs to CSV.

## Pipeline

For each frame, the program performs the following steps:

1. Read a frame from the video.
2. Apply Gaussian Blur to reduce noise.
3. Convert RGB to HSV and create masks for red, green, and yellow; apply morphological opening and closing.
4. Detect contours, then calculate bounding boxes, areas, and centroids; classify object shapes and sizes.
5. Draw the counting line and mark objects as counted when their centroids are within 10 pixels of the line.
6. Evaluate `PASS`/`FAIL` based on valid size, color, and shape criteria.
7. Display the results, save the output video, and write detection logs to CSV.

![Demo Result](Images/image.png)

The processing modules are located in `src/`: `preprocess.py`, `color_segmentation.py`, `feature_extraction.py`, `extract_object_counting_feature.py`, and `evaluation_object_detection.py`. `src/tracker.py` provides compatible imports.

## Requirements

- Python 3.9 or later.
- An input video. By default, the program reads `Inputs/Input.mp4`.
- A desktop environment that supports OpenCV windows for real-time video display.

## Installation

From the project directory, create a virtual environment and install the required libraries:

```bash
python -m venv .venv
```

Activate the virtual environment according to your operating system, then run:

```bash
python -m pip install -r requirements.txt
```

## Running the Project

Run the program using the default video:

```bash
python main.py
```

Or specify the video path and the locations for saving the CSV log and output video:

```bash
python main.py "Inputs/Input.mp4" --csv "Outputs/detections.csv" --output-video "Outputs/output.mp4"
```

The video display window shows bounding boxes, track IDs, colors, shapes, and sizes. The counts of circles, squares, and triangles that have crossed the line are displayed at the top. Press `q` to stop the program.

## Results

- Annotated video: `Outputs/output.mp4`.
- Detection log: `Outputs/detections.csv`.
- CSV columns: `track_id`, `frame`, `color`, `shape`, `size`, `area`, `bbox width`, `bbox height`, `status`.

## Notes

- HSV thresholds and area thresholds in `src/` may need to be adjusted depending on lighting conditions, product colors, and video resolution.
- Object size is classified based on the ratio of contour area to frame area: below 1% is `small`, from 1% to below 5% is `medium`, and 5% or above is `large`.
- IDs across frames are matched based on the nearest centroid and the same color. This is a simple tracking method and may cause mismatches when objects overlap or are close to each other.