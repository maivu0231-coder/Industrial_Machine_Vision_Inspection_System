"""Backward-compatible imports; implementations live in focused modules."""

from .color_segmentation import color_segmentation
from .evaluation_object_detection import evaluation_object_detection
from .extract_object_counting_feature import extract_object_counting_feature
from .feature_extraction import feature_extraction
from .preprocess import preprocess

__all__ = [
    "preprocess",
    "color_segmentation",
    "feature_extraction",
    "extract_object_counting_feature",
    "evaluation_object_detection",
]
