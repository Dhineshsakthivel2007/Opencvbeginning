import datetime  # Library for handling date and time
import cv2  # OpenCV library
from ultralytics import YOLO  # YOLO model for object detection
from deep_sort_realtime.deepsort_tracker import DeepSort  # DeepSORT for tracking

# Load YOLOv8 model (download the model if needed)
model = YOLO("yolov8n.pt")  # Using YOLOv8 Nano model (change to yolov8m.pt or yolov8l.pt for higher accuracy)

# Initialize DeepSORT tracker
tracker = DeepSort(max_age=30)

# Capture video from webcam (use a video file path if needed)
capture = cv2.VideoCapture(0)  # Change to "video.mp4" for a file

while True:
    ret, frame = capture.read()
    
    if not ret:
        print("Error: Could not read frame.")
        break

    # Get detections from YOLO model
    results = model(frame)
    
    detections = []
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])  # Bounding box coordinates
            confidence = float(box.conf[0])  # Confidence score
            class_id = int(box.cls[0])  # Class ID

            # Add detection if confidence is high
            if confidence > 0.5:
                detections.append(([x1, y1, x2, y2], confidence, class_id))

    # Track objects using DeepSORT
    tracks = tracker.update_tracks(detections, frame=frame)

    # Draw bounding boxes and track IDs
    for track in tracks:
        if not track.is_confirmed():
            continue

        track_id = track.track_id
        ltrb = track.to_ltrb()  # Left, top, right, bottom coordinates
        x1, y1, x2, y2 = map(int, ltrb)

        # Draw bounding box
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        # Display track ID
        cv2.putText(frame, f"ID: {track_id}", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Show the output frame
    cv2.imshow("YOLO + DeepSORT Tracking", frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
capture.release()
cv2.destroyAllWindows()
