# Project 01: OpenCV Basics

## 🎯 Learning Objectives

Master fundamental OpenCV operations:
- Image I/O (read, display, save)
- Drawing primitives (lines, rectangles, circles, text)
- Camera/webcam access
- Basic transformations (resize, rotate, crop)
- Color space conversions (BGR, RGB, HSV, grayscale)

---

## 📋 What's Covered

### 1. Image Operations
- Load images from disk
- Display in windows with `cv2.imshow()`
- Save processed results
- Resize and crop images

### 2. Drawing Functions
- Lines: `cv2.line()`
- Rectangles: `cv2.rectangle()`
- Circles: `cv2.circle()`
- Text: `cv2.putText()`
- Polygons: `cv2.polylines()`

### 3. Camera Input
- Access webcam: `cv2.VideoCapture(0)`
- Read frames in loop
- Display live video
- Keyboard controls for interaction

---

## 📁 Files

| File | Description |
|------|-------------|
| `draw_on_image.py` | Drawing shapes and text on images |
| `test_camera.py` | Webcam access and live video display |

---

## 🚀 Usage

```powershell
# Test webcam and basic display
python test_camera.py

# Drawing practice
python draw_on_image.py
```

**Controls (test_camera.py):**
- Press `q` to quit
- Press `s` to save current frame
- Press `c` to toggle color/grayscale

---

## 🎓 Key Concepts Learned

### Color Spaces
```python
# BGR to Grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# BGR to HSV (better for color filtering)
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# BGR to RGB (for Matplotlib display)
rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
```

### Camera Loop Pattern
```python
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Process frame here
    cv2.imshow('Frame', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

### Drawing Basics
```python
# Draw rectangle
cv2.rectangle(img, (x1, y1), (x2, y2), (B,G,R), thickness)

# Add text
cv2.putText(img, "Hello", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 
            font_scale, (B,G,R), thickness)
```

---

## 💡 Common Pitfalls & Solutions

| Issue | Solution |
|-------|----------|
| **Image not displaying** | Check `cv2.waitKey()` is called after `imshow()` |
| **Camera not found** | Try different indices: `VideoCapture(1)`, `VideoCapture(2)` |
| **Colors look wrong** | OpenCV uses BGR, not RGB! Convert for display |
| **Window won't close** | Add `cv2.destroyAllWindows()` |

---

## 🔬 Practical Exercises

### Exercise 1: Color Picker
Modify `draw_on_image.py` to:
- Click on image to get pixel color
- Display BGR and HSV values
- Draw circle at clicked point

### Exercise 2: Simple Paint App
Create program that:
- Draws lines by dragging mouse
- Changes color with keyboard (r/g/b keys)
- Clears with 'c' key
- Saves drawing with 's' key

### Exercise 3: Video Effects
Enhance `test_camera.py` with:
- Grayscale toggle
- Blur effect (Gaussian blur)
- Edge detection (Canny)
- Mirror/flip image

---

## 🛠️ Skills Demonstrated

- OpenCV library fundamentals
- Image and video I/O
- Event handling (keyboard/mouse)
- Real-time video processing
- Color space understanding

---

## 🚀 Next Steps

After mastering basics:
1. ✅ Move to **shape detection** (contours, edges)
2. ✅ Learn **color-based tracking** (HSV filtering)
3. ✅ Explore **face/object detection**
4. ✅ Try **deep learning** (YOLO, etc.)

---

*Project Status: ✅ Foundational*  
*Last Updated: November 2025*
