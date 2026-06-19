"""
vision.py — Core computer vision operations used by the Smart Vision Toolkit.

Each function takes a BGR numpy image (as read by cv2.imread) and returns
(processed_image, metadata_dict).

Object detection uses OpenCV's DNN module with the lightweight MobileNet-SSD
model (Caffe). Weights are downloaded on first run via download_models.py
and cached in app/models/.
"""

import os
import cv2
import numpy as np

MODEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")

SSD_PROTOTXT = os.path.join(MODEL_DIR, "MobileNetSSD_deploy.prototxt")
SSD_WEIGHTS = os.path.join(MODEL_DIR, "MobileNetSSD_deploy.caffemodel")

CLASSES = [
    "background", "aeroplane", "bicycle", "bird", "boat", "bottle", "bus",
    "car", "cat", "chair", "cow", "diningtable", "dog", "horse",
    "motorbike", "person", "pottedplant", "sheep", "sofa", "train",
    "tvmonitor",
]

_net_cache = None


def _get_detection_net():
    global _net_cache
    if _net_cache is None:
        if not (os.path.exists(SSD_PROTOTXT) and os.path.exists(SSD_WEIGHTS)):
            raise FileNotFoundError(
                "Detection model not found. Run `python download_models.py` first."
            )
        _net_cache = cv2.dnn.readNetFromCaffe(SSD_PROTOTXT, SSD_WEIGHTS)
    return _net_cache


def detect_objects(image: np.ndarray, conf_threshold: float = 0.4):
    """Detect common objects using MobileNet-SSD and draw bounding boxes."""
    net = _get_detection_net()
    h, w = image.shape[:2]

    blob = cv2.dnn.blobFromImage(
        cv2.resize(image, (300, 300)), 0.007843, (300, 300), 127.5
    )
    net.setInput(blob)
    detections = net.forward()

    output = image.copy()
    found = []

    for i in range(detections.shape[2]):
        confidence = float(detections[0, 0, i, 2])
        if confidence < conf_threshold:
            continue
        idx = int(detections[0, 0, i, 1])
        label = CLASSES[idx] if idx < len(CLASSES) else str(idx)
        box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
        (x1, y1, x2, y2) = box.astype("int")

        cv2.rectangle(output, (x1, y1), (x2, y2), (0, 220, 120), 2)
        text = f"{label}: {confidence * 100:.1f}%"
        cv2.putText(
            output, text, (x1, max(y1 - 8, 12)),
            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 220, 120), 2,
        )
        found.append({"label": label, "confidence": round(confidence, 3)})

    meta = {"objects_found": len(found), "detections": found}
    return output, meta


_face_cascade_cache = None


def _get_face_cascade():
    global _face_cascade_cache
    if _face_cascade_cache is None:
        path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        _face_cascade_cache = cv2.CascadeClassifier(path)
    return _face_cascade_cache


def anonymize_faces(image: np.ndarray):
    """Detect faces with Haar cascades and blur them for privacy."""
    cascade = _get_face_cascade()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40))

    output = image.copy()
    for (x, y, w, h) in faces:
        roi = output[y:y + h, x:x + w]
        blurred = cv2.GaussianBlur(roi, (51, 51), 30)
        output[y:y + h, x:x + w] = blurred
        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 180, 255), 1)

    meta = {"faces_blurred": len(faces)}
    return output, meta


def remove_background(image: np.ndarray):
    """
    Simple background removal using GrabCut, seeded with a center-biased
    rectangle. Works best on a clear foreground subject.
    """
    h, w = image.shape[:2]
    mask = np.zeros((h, w), np.uint8)

    margin_x, margin_y = int(w * 0.08), int(h * 0.08)
    rect = (margin_x, margin_y, w - 2 * margin_x, h - 2 * margin_y)

    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)

    cv2.grabCut(image, mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT)

    final_mask = np.where((mask == 2) | (mask == 0), 0, 1).astype("uint8")
    b, g, r = cv2.split(image)
    alpha = (final_mask * 255).astype("uint8")
    output = cv2.merge([b, g, r, alpha])

    fg_pixels = int(final_mask.sum())
    meta = {"foreground_pixels": fg_pixels, "total_pixels": h * w}
    return output, meta


def edge_detect(image: np.ndarray):
    """Canny edge detection with light preprocessing."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)
    output = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    edge_pixels = int(np.count_nonzero(edges))
    meta = {"edge_pixels": edge_pixels}
    return output, meta
