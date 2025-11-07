from ultralytics import YOLO

model = YOLO(r"runs\detect\train5\weights\best.pt")

results = model.predict(source="test.jpg", show=True)
