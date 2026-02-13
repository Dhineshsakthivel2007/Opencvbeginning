# from ultralytics import YOLO
# import cv2 as cv
# import os
# import time

# # Load YOLOv8 model (default model; use yolov8n.pt or custom if available)
# model = YOLO("yolov8n.pt")

# # Open webcam
# video = cv.VideoCapture(0)

# # Create folder to save detected objects
# output_folder = "detected_objects"
# os.makedirs(output_folder, exist_ok=True)

# while True:
#     istrue, frame = video.read()
#     if not istrue:
#         print("Frame not read properly")
#         continue

#     # Run YOLOv8 detection
#     results = model(frame)

#     # Process each detected object
#     for box in results[0].boxes:
#         x1, y1, x2, y2 = map(int, box.xyxy[0])  # Bounding box
#         cls_id = int(box.cls[0])               # Class ID
#         conf = float(box.conf[0])              # Confidence
#         class_name = model.names[cls_id]       # Class name

#         # Only save if confidence > 0.5 (you can change it)
#         if conf > 0.5:
#             # Crop object from frame
#             cropped = frame[y1:y2, x1:x2]

#             # Generate unique filename using tim
#             timestamp = int(time.time() * 1000)
#             filename = f"{output_folder}/{class_name}_{timestamp}.jpg"

#             # Save cropped object
#             cv.imwrite(filename, cropped)
#             print(f"Saved: {filename}")qqqq
#     # Show annotated frame
#     annotated_frame = results[0].plot()
#     cv.imshow("mark1", annotated_frame)

#     # Press 'q' to exit
#     if cv.waitKey(1) & 0xFF == ord('q'):
#         break

# # Release resources
# video.release()
# cv.destroyAllWindows()
from ultralytics import YOLO
import cv2
import os
import time
import piexif
from PIL import Image
import geocoder

# Load YOLO model
model = YOLO("yolov8n.pt")

# Create output folder
output_folder = "geo_tagged_objects"
os.makedirs(output_folder, exist_ok=True)

# Function to convert GPS to EXIF format
def to_deg(value, loc):
    deg = int(value)
    min_ = int((value - deg) * 60)
    sec = float(((value - deg) * 60 - min_) * 60)
    return [(deg, 1), (min_, 1), (int(sec * 100), 100)]

def gps_ifd(lat, lng):
    lat_deg = to_deg(abs(lat), "N" if lat >= 0 else "S")
    lng_deg = to_deg(abs(lng), "E" if lng >= 0 else "W")

    return {
        piexif.GPSIFD.GPSLatitudeRef: b'N' if lat >= 0 else b'S',
        piexif.GPSIFD.GPSLatitude: lat_deg,
        piexif.GPSIFD.GPSLongitudeRef: b'E' if lng >= 0 else b'W',
        piexif.GPSIFD.GPSLongitude: lng_deg
    }

# Get approximate location (based on IP)
g = geocoder.ip('me')
latitude, longitude = g.latlng if g.latlng else (0.0, 0.0)

# Start webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Frame not captured")
        continue

    results = model(frame)

    for box in results[0].boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        class_name = model.names[cls_id]

        if conf > 0.5:
            # Crop object
            cropped = frame[y1:y2, x1:x2]
            timestamp = int(time.time() * 1000)
            filename = f"{class_name}_{timestamp}.jpg"
            filepath = os.path.join(output_folder, filename)

            # Save cropped image temporarily
            cv2.imwrite(filepath, cropped)

            # Add GPS EXIF tag
            exif_dict = {"GPS": gps_ifd(latitude, longitude)}
            exif_bytes = piexif.dump(exif_dict)

            image = Image.open(filepath)
            image.save(filepath, exif=exif_bytes)

            print(f"Saved with geotag: {filepath}")

    # Show annotated frame
    annotated = results[0].plot()
    cv2.imshow("Detection", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
