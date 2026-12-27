from ultralytics import YOLO

model = YOLO("weights/best.pt")

def detect(frame):
    return model(frame, conf=0.25, verbose=False)
