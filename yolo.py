from ultralytics import YOLO
import cv2

# Load custom trained model
model = YOLO("path/to/bes.pt")  # Change to your trained model path

# Read image
img = cv2.imread(r"C:\Users\DHINESH\OneDrive\Pictures\sanjayedge.jpg")

# Perform detection
results = model(img)

# Display results
cv2.imshow("Detection", results[0].plot())  # Show image with bounding boxes
cv2.waitKey(0)
cv2.destroyAllWindows()
