"""Weapon, fire and animal detection. Press 'q' to quit.

Usage:
    python detect.py              # webcam
    python detect.py photo.jpg    # image
    python detect.py video.mp4    # video
"""
import sys
from pathlib import Path

import cv2
from ultralytics import YOLO

MODEL_PATH = Path(__file__).with_name("best.pt")
CONFIDENCE = 0.5  # Raise to reduce false detections, lower to catch more
DANGER = {"handgun", "rifle", "fire"}
IMAGE_TYPES = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def annotate(model, frame):
    """Run detection, draw boxes and add a warning for dangerous classes."""
    result = model(frame, conf=CONFIDENCE, verbose=False)[0]
    output = result.plot()
    found = sorted({result.names[int(c)] for c in result.boxes.cls} & DANGER)
    if found:
        cv2.putText(output, "WARNING: " + ", ".join(found).upper(), (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
    return output


def main():
    if not MODEL_PATH.exists():
        sys.exit(f"ERROR: model not found: {MODEL_PATH}")
    model = YOLO(MODEL_PATH)
    source = sys.argv[1] if len(sys.argv) > 1 else 0
    title = "Weapon and Animal Detection"

    if source != 0 and Path(source).suffix.lower() in IMAGE_TYPES:
        image = cv2.imread(source)
        if image is None:
            sys.exit(f"ERROR: could not read image: {source}")
        cv2.imshow(title, annotate(model, image))
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        return

    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        sys.exit("ERROR: could not open the webcam or video file")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            cv2.imshow(title, annotate(model, frame))
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()