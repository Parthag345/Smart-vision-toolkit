"""
Smart Vision Toolkit
A web-based computer vision toolkit: object detection, face anonymization,
background removal, and edge detection — built with Flask + OpenCV.

Author: community contribution-ready template
License: MIT
"""

import os
import uuid
import cv2
import numpy as np
from flask import Flask, render_template, request, send_from_directory, jsonify, url_for
from werkzeug.utils import secure_filename

from vision import (
    detect_objects,
    anonymize_faces,
    remove_background,
    edge_detect,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "bmp", "webp"}

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB upload limit


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/process", methods=["POST"])
def process():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]
    mode = request.form.get("mode", "detect")

    if file.filename == "" or not allowed_file(file.filename):
        return jsonify({"error": "Invalid or missing file"}), 400

    ext = file.filename.rsplit(".", 1)[1].lower()
    uid = uuid.uuid4().hex
    in_name = secure_filename(f"{uid}_input.{ext}")
    out_name = secure_filename(f"{uid}_output.png")

    in_path = os.path.join(UPLOAD_DIR, in_name)
    out_path = os.path.join(OUTPUT_DIR, out_name)
    file.save(in_path)

    image = cv2.imread(in_path)
    if image is None:
        return jsonify({"error": "Could not read image. Try a different file."}), 400

    try:
        if mode == "detect":
            result, meta = detect_objects(image)
        elif mode == "face_blur":
            result, meta = anonymize_faces(image)
        elif mode == "bg_remove":
            result, meta = remove_background(image)
        elif mode == "edges":
            result, meta = edge_detect(image)
        else:
            return jsonify({"error": f"Unknown mode '{mode}'"}), 400
    except Exception as exc:  # surfaced to the UI rather than a bare 500
        return jsonify({"error": f"Processing failed: {exc}"}), 500

    cv2.imwrite(out_path, result)

    return jsonify(
        {
            "result_url": url_for("get_output", filename=out_name),
            "meta": meta,
        }
    )


@app.route("/outputs/<filename>")
def get_output(filename):
    return send_from_directory(OUTPUT_DIR, filename)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
