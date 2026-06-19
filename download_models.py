"""
download_models.py — Fetches the MobileNet-SSD weights used for object
detection. Run this once after installing dependencies:

    python download_models.py

Models are saved into app/models/.
"""

import os
import urllib.request

MODEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")
os.makedirs(MODEL_DIR, exist_ok=True)

FILES = {
    "MobileNetSSD_deploy.prototxt": (
        "https://raw.githubusercontent.com/chuanqi305/MobileNet-SSD/master/"
        "deploy.prototxt"
    ),
    "MobileNetSSD_deploy.caffemodel": (
        "https://github.com/chuanqi305/MobileNet-SSD/raw/master/"
        "mobilenet_iter_73000.caffemodel"
    ),
}


def download(name: str, url: str):
    dest = os.path.join(MODEL_DIR, name)
    if os.path.exists(dest):
        print(f"[skip] {name} already present")
        return
    print(f"[fetch] {name} ...")
    try:
        urllib.request.urlretrieve(url, dest)
        print(f"[done] saved to {dest}")
    except Exception as exc:
        print(f"[error] failed to download {name}: {exc}")
        print(
            "If this mirror is unavailable, search for "
            "'MobileNetSSD_deploy.caffemodel' + 'MobileNetSSD_deploy.prototxt' "
            "and place both files manually into app/models/."
        )


if __name__ == "__main__":
    for fname, url in FILES.items():
        download(fname, url)
