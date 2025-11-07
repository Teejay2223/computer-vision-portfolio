# 🎓 Computer Vision Cheat Sheet

Quick reference for common OpenCV and CV operations.

---

## 📷 Image I/O

```python
import cv2

# Read image
img = cv2.imread("image.jpg")              # Color
img_gray = cv2.imread("image.jpg", 0)      # Grayscale

# Write image
cv2.imwrite("output.jpg", img)

# Display image
cv2.imshow("Window Name", img)
cv2.waitKey(0)                             # Wait for key press
cv2.destroyAllWindows()

# Get image properties
height, width = img.shape[:2]              # Height, Width
channels = img.shape[2] if len(img.shape) == 3 else 1
print(f"Size: {width}x{height}, Channels: {channels}")
```

---

## 🎥 Video/Camera

```python
# Open camera (0 = default, 1 = external)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    cv2.imshow("Camera", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Video file
cap = cv2.VideoCapture("video.mp4")
```

---

## 🎨 Color Spaces

```python
# BGR to Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# BGR to HSV (better for color detection)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# BGR to RGB (for matplotlib/PIL)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# HSV ranges for common colors:
# Red: H=[0-10, 160-180], S=[100-255], V=[100-255]
# Green: H=[40-80], S=[100-255], V=[100-255]
# Blue: H=[100-130], S=[100-255], V=[100-255]
# Yellow: H=[20-40], S=[100-255], V=[100-255]
```

---

## 🖌️ Drawing

```python
# Rectangle
cv2.rectangle(img, (x1, y1), (x2, y2), (B, G, R), thickness)
cv2.rectangle(img, (50, 50), (200, 200), (0, 255, 0), 2)  # Green, 2px

# Circle
cv2.circle(img, (cx, cy), radius, (B, G, R), thickness)
cv2.circle(img, (100, 100), 30, (255, 0, 0), -1)  # Blue, filled

# Line
cv2.line(img, (x1, y1), (x2, y2), (B, G, R), thickness)
cv2.line(img, (0, 0), (100, 100), (0, 0, 255), 3)  # Red, 3px

# Text
cv2.putText(img, "Text", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 
            font_scale, (B, G, R), thickness)
cv2.putText(img, "Hello", (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
            1, (255, 255, 255), 2)
```

---

## 🔍 Filtering & Preprocessing

```python
# Blur
blur = cv2.GaussianBlur(img, (5, 5), 0)           # Gaussian
blur = cv2.medianBlur(img, 5)                     # Median (better for salt-pepper)
blur = cv2.bilateralFilter(img, 9, 75, 75)       # Edge-preserving

# Thresholding
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
_, thresh_inv = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)
thresh_adapt = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                     cv2.THRESH_BINARY, 11, 2)

# Edge Detection
edges = cv2.Canny(gray, threshold1=50, threshold2=150)

# Morphological Operations
kernel = np.ones((5, 5), np.uint8)
erosion = cv2.erode(img, kernel, iterations=1)
dilation = cv2.dilate(img, kernel, iterations=1)
opening = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)   # Erosion then dilation
closing = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)  # Dilation then erosion
```

---

## 📐 Contours

```python
# Find contours
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, 
                                       cv2.CHAIN_APPROX_SIMPLE)

# Draw all contours
cv2.drawContours(img, contours, -1, (0, 255, 0), 2)

# Loop through contours
for cnt in contours:
    # Area
    area = cv2.contourArea(cnt)
    
    # Perimeter
    perimeter = cv2.arcLength(cnt, closed=True)
    
    # Bounding box
    x, y, w, h = cv2.boundingRect(cnt)
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
    # Centroid
    M = cv2.moments(cnt)
    if M["m00"] != 0:
        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])
    
    # Approximate shape
    epsilon = 0.02 * perimeter
    approx = cv2.approxPolyDP(cnt, epsilon, True)
    num_corners = len(approx)
    
    # Shape classification
    if num_corners == 3:
        shape = "Triangle"
    elif num_corners == 4:
        shape = "Rectangle"
    elif num_corners > 4:
        shape = "Circle"
```

---

## 🎯 Color Detection (HSV Masking)

```python
# Convert to HSV
hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

# Define color range (example: blue)
lower_blue = np.array([100, 50, 50])
upper_blue = np.array([130, 255, 255])

# Create mask
mask = cv2.inRange(hsv, lower_blue, upper_blue)

# Apply mask
result = cv2.bitwise_and(frame, frame, mask=mask)

# Clean up mask
kernel = np.ones((5, 5), np.uint8)
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
```

---

## 🤖 Object Detection

### Haar Cascades (Face Detection)
```python
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

for (x, y, w, h) in faces:
    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
```

### YOLO
```python
from ultralytics import YOLO

# Load model
model = YOLO("yolov8n.pt")  # nano, small, medium, large, xlarge

# Predict
results = model.predict(source="image.jpg", conf=0.5, show=True)

# Real-time
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    results = model.predict(frame, conf=0.5)
    annotated = results[0].plot()
    cv2.imshow("YOLO", annotated)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
```

---

## ✋ MediaPipe (Hand Tracking)

```python
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

with mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7) as hands:
    while True:
        ret, frame = cap.read()
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, 
                                      mp_hands.HAND_CONNECTIONS)
        
        cv2.imshow("Hands", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
```

---

## 🔧 Utility Functions

### Resize Image
```python
# By scale
resized = cv2.resize(img, None, fx=0.5, fy=0.5)  # 50%

# To specific size
resized = cv2.resize(img, (width, height))

# Keep aspect ratio
def resize_with_aspect_ratio(img, width=None, height=None):
    h, w = img.shape[:2]
    if width is None:
        r = height / h
        dim = (int(w * r), height)
    else:
        r = width / w
        dim = (width, int(h * r))
    return cv2.resize(img, dim)
```

### Flip & Rotate
```python
flipped_h = cv2.flip(img, 1)      # Horizontal
flipped_v = cv2.flip(img, 0)      # Vertical
flipped_both = cv2.flip(img, -1)  # Both

# Rotate (around center)
(h, w) = img.shape[:2]
center = (w // 2, h // 2)
M = cv2.getRotationMatrix2D(center, angle=45, scale=1.0)
rotated = cv2.warpAffine(img, M, (w, h))
```

### Stack Images (for comparison)
```python
# Horizontal
hstack = np.hstack([img1, img2, img3])

# Vertical
vstack = np.vstack([img1, img2, img3])

# Grid
row1 = np.hstack([img1, img2])
row2 = np.hstack([img3, img4])
grid = np.vstack([row1, row2])
```

---

## 🎮 Interactive Tools

### Trackbars
```python
def nothing(x):
    pass

cv2.namedWindow("Trackbars")
cv2.createTrackbar("Threshold", "Trackbars", 127, 255, nothing)

while True:
    threshold = cv2.getTrackbarPos("Threshold", "Trackbars")
    # Use threshold value...
```

### Mouse Events
```python
def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Clicked at: ({x}, {y})")
        cv2.circle(img, (x, y), 5, (0, 0, 255), -1)

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", mouse_callback)
```

---

## 📊 Performance Tips

```python
# Timer
import time
start = time.time()
# ... your code ...
print(f"Time: {time.time() - start:.3f}s")

# FPS Counter
fps = cap.get(cv2.CAP_PROP_FPS)
print(f"FPS: {fps}")

# Reduce resolution for speed
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Skip frames
frame_skip = 2
frame_count = 0
while True:
    ret, frame = cap.read()
    frame_count += 1
    if frame_count % frame_skip != 0:
        continue
    # Process every 2nd frame
```

---

## 🐛 Debugging

```python
# Check if image loaded
img = cv2.imread("image.jpg")
if img is None:
    print("Error: Image not found")
    
# Print shapes
print(f"Image shape: {img.shape}")  # (height, width, channels)

# Check data type
print(f"Data type: {img.dtype}")    # uint8, float32, etc.

# Value range
print(f"Min: {img.min()}, Max: {img.max()}")

# Show multiple steps
cv2.imshow("1. Original", img)
cv2.imshow("2. Gray", gray)
cv2.imshow("3. Blur", blur)
cv2.imshow("4. Edges", edges)
cv2.waitKey(0)
```

---

## 🎯 Common Patterns

### Process Frame Template
```python
def process_frame(frame):
    # 1. Preprocessing
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # 2. Detection
    edges = cv2.Canny(blur, 50, 150)
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, 
                                   cv2.CHAIN_APPROX_SIMPLE)
    
    # 3. Analysis
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < 100:
            continue
        x, y, w, h = cv2.boundingRect(cnt)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
    return frame

# Main loop
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    result = process_frame(frame)
    cv2.imshow("Result", result)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

---

## 💾 Save your work!

```python
# Save image
cv2.imwrite("result.jpg", img)

# Save video
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output.avi', fourcc, 20.0, (640, 480))

while True:
    ret, frame = cap.read()
    # ... process frame ...
    out.write(frame)
    
out.release()
```

---

**🎓 Keep this cheat sheet handy while coding!**
