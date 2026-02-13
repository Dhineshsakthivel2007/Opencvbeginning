import cv2

# Step 1: Read Image
img = cv2.imread(r"C:\Users\DHINESH\OneDrive\Pictures\sanjayedge.jpg")
img = cv2.resize(img, (600, 600))

# Step 2: Convert to Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 3: Blur to remove noise
gray_blur = cv2.medianBlur(gray, 5)

# Step 4: Edge Detection (Canny or Adaptive)
edges = cv2.Canny(gray_blur, 100, 200)

# --- FIX: Invert edges ---
edges_inv = cv2.bitwise_not(edges)

# Step 5: Apply multiple bilateral filters to smooth colors
color = img
for _ in range(2):  # you can increase to 5 for smoother cartoon
    color = cv2.bilateralFilter(color, d=9, sigmaColor=100, sigmaSpace=100)

# Step 6: Use edges as mask
edges_inv = cv2.cvtColor(edges_inv, cv2.COLOR_GRAY2BGR)
cartoon = cv2.bitwise_and(color, edges_inv)

# Step 7: Show result
cv2.imshow("Original", img)
cv2.imshow("Cartoon", cartoon)
cv2.waitKey(0)
cv2.destroyAllWindows()
