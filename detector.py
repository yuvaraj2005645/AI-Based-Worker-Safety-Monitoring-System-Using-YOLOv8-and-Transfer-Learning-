from ultralytics import YOLO
from config import MODEL_PATH

model = YOLO("models/best.pt")

def detect_frame(frame):
    results = model(frame)

    annotated_frame = results[0].plot()

    return annotated_frame, results