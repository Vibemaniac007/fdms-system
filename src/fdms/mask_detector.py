"""
Face-mask detection interface.

The original bachelor project used a computer-vision based mask-compliance
workflow. This reconstructed module keeps the detector interface clean so a real
model can be added later without changing the rest of the system.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import cv2
import numpy as np


@dataclass(frozen=True)
class MaskPrediction:
    """Result returned by a mask detector."""

    mask_detected: bool
    confidence: float
    source: str


class MaskDetector:
    """
    Camera/model wrapper for face-mask prediction.

    This class currently provides a safe placeholder interface. A real project
    deployment should load a trained model file and implement the preprocessing
    expected by that model.
    """

    def __init__(self, model_path: Optional[Path] = None) -> None:
        self.model_path = model_path

    def predict_from_frame(self, frame: np.ndarray) -> MaskPrediction:
        """
        Predict whether a mask is present in one camera frame.

        The placeholder raises a clear error instead of pretending to detect
        masks. This is better engineering practice than silently returning fake
        AI results.
        """
        if frame.size == 0:
            raise ValueError("Cannot run mask detection on an empty frame.")

        if self.model_path is None:
            raise NotImplementedError(
                "No trained mask model is configured. Add a model file and "
                "implement model-specific inference here."
            )

        raise NotImplementedError(
            "Model loading is intentionally left as an extension point because "
            "the original trained model file is not available."
        )

    def read_camera_frame(self, camera_index: int = 0) -> np.ndarray:
        """Capture one frame from a webcam using OpenCV."""
        capture = cv2.VideoCapture(camera_index)
        try:
            success, frame = capture.read()
            if not success:
                raise RuntimeError(f"Could not read from camera index {camera_index}.")
            return frame
        finally:
            capture.release()

