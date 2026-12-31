# Weapon and Animal Detection System

Real-time detection of weapons, fire and animals from a webcam, image or video, using a YOLO11n model and OpenCV.

> **Note:** This is a learning project. It can miss objects or raise false alarms, so do not rely on it for safety or security decisions.

## Detected Classes

| Group | Classes |
|---|---|
| Animals | deer, elephant, giraffe, tiger, wild_boar, zebra |
| Weapons and hazards | handgun, rifle, fire |
| Others | human, other |

A red warning appears on screen when a handgun, rifle or fire is detected.

## Requirements

- Python 3.12 recommended
- A webcam (for live detection)

## Installation

Replace `<your-username>` and `<repo-name>` with your own.

```powershell
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

```powershell
python detect.py              # webcam
python detect.py photo.jpg    # image
python detect.py video.mp4    # video
```

Press `q` to quit the webcam or video view. For an image, press any key.

## Model

- Architecture: YOLO11n (object detection)
- Image size: 640
- Training: 60 epochs
- Weights: `best.pt`

## Settings

Change `CONFIDENCE` (default `0.5`) in `detect.py`. Raise it to reduce false detections, or lower it to catch more objects.

## Project Structure

```
.
├── best.pt
├── detect.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Acknowledgements

Built with [Ultralytics YOLO](https://github.com/ultralytics/ultralytics), which is licensed under AGPL-3.0.