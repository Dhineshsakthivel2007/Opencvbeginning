import cv2
import datetime
# from gps import gps, WATCH_ENABLE  # If using GPS module
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

# Dummy GPS data (replace with live data from your GPS module)
latitude = 12.9716
longitude = 77.5946

def add_geotag(image_path, lat, lon):
    from exif import Image as ExifImage
    with open(image_path, 'rb') as img_file:
        img = ExifImage(img_file)
    img.gps_latitude = (int(lat), int((lat % 1) * 60), int((((lat % 1) * 60) % 1) * 60))
    img.gps_latitude_ref = 'N' if lat >= 0 else 'S'
    img.gps_longitude = (int(lon), int((lon % 1) * 60), int((((lon % 1) * 60) % 1) * 60))
    img.gps_longitude_ref = 'E' if lon >= 0 else 'W'
    with open(image_path, 'wb') as new_image:
        new_image.write(img.get_file())

# Object detection placeholder
object_detected = True  # Assume object detection returns True

if object_detected:
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    if ret:
        filename = f"photo_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        cv2.imwrite(filename, frame)
        add_geotag(filename, latitude, longitude)
    cap.release()
