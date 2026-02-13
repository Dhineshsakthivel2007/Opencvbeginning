import torch
import cv2

# Load YOLOv5 model (you can also use YOLOv8 if needed)
model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)

# Set model to detect only people (class 0 in COCO dataset)
model.classes = [0]  # 0 = 'person'

# Start video capture from drone camera or webcam
cap = cv2.VideoCapture(0)  # change '0' to the drone camera stream if needed

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run detection
    results = model(frame)

    # Render results
    annotated_frame = results.render()[0]

    # Count number of survivors detected
    detections = results.pandas().xyxy[0]
    num_people = len(detections)

    # Display result
    cv2.putText(annotated_frame, f"Survivors Detected: {num_people}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Survivor Detection", annotated_frame)

    # Press 'q' to quit
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()