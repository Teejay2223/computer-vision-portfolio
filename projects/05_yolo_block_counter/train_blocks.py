from ultralytics import YOLO

model = YOLO("yolov8n.pt") # using nano model
model.train(data="block_data.yaml", epochs=30, imgsz=640)