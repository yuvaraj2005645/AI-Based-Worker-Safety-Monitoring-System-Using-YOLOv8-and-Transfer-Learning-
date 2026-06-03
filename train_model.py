from ultralytics import YOLO

# Load base YOLO model
model = YOLO("yolov8n.pt")

# Train on your dataset
"""results = model.train(
    data="data.yaml",
    epochs=50,
    imgsz=640,
    batch=16,
    project="runs",
    name="ppe_training"
)"""
results = model.train(
    data="data.yaml",
    epochs=2,
    imgsz=320,
    batch=8,
    project="runs",
    name="ppe_training"
)

print("Training Completed!")