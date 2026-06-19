"""
Basic unit tests for the Smart Vision Toolkit.
Run with: pytest tests/ -v
"""

import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from vision import edge_detect, anonymize_faces  # noqa: E402


def make_blank_image(h=200, w=200):
    return np.full((h, w, 3), 255, dtype=np.uint8)


def test_edge_detect_returns_same_shape():
    img = make_blank_image()
    result, meta = edge_detect(img)
    assert result.shape[:2] == img.shape[:2]
    assert "edge_pixels" in meta


def test_edge_detect_blank_image_has_no_edges():
    img = make_blank_image()
    _, meta = edge_detect(img)
    assert meta["edge_pixels"] == 0


def test_anonymize_faces_on_blank_image_finds_no_faces():
    img = make_blank_image()
    result, meta = anonymize_faces(img)
    assert meta["faces_blurred"] == 0
    assert result.shape == img.shape


def test_anonymize_faces_output_type():
    img = make_blank_image()
    result, _ = anonymize_faces(img)
    assert isinstance(result, np.ndarray)
