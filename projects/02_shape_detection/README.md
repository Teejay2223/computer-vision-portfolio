# Project 02: Shape Detection with Contours

## 🎯 Problem Statement

**Goal:** Detect and classify geometric shapes (rectangles, circles, polygons) in images using classical computer vision techniques.

**Applications:**
- Quality inspection (detect defects in manufactured parts)
- Document scanning (find rectangular documents)
- Object sorting by shape
- Part recognition in assembly lines

---

## 📋 Solution Overview

Implemented contour-based shape detection:
1. Preprocess images (grayscale, blur, edge detection)
2. Find contours using OpenCV's findContours
3. Filter contours by area, perimeter, aspect ratio
4. Approximate polygons to classify shapes
5. Draw bounding boxes and labels

---

## 🛠️ Technical Details

### Pipeline Steps

1. **Preprocessing:**
   - Convert to grayscale
   - Gaussian blur (reduce noise)
   - Canny edge detection

2. **Contour Detection:**
   - `cv2.findContours()` with RETR_EXTERNAL
   - Hierarchy analysis for nested shapes

3. **Filtering:**
   - Minimum area threshold (remove noise)
   - Aspect ratio analysis (width/height)
   - Perimeter-based filtering

4. **Shape Classification:**
   - Rectangle: 4 corners, aspect ratio ~1 for squares
   - Circle: contour area ≈ π × radius²
   - Polygon: approxPolyDP for vertex count

---

## 📁 Files

| File | Description |
|------|-------------|
| `contours_basic.py` | Fundamental contour detection and visualization |
| `detect_rectangles.py` | Specialized rectangle detection with aspect ratio filtering |

---

## 🚀 Usage

```powershell
# Basic contour detection
python contours_basic.py

# Rectangle-specific detection
python detect_rectangles.py
```

**Expected Output:**
- Contours drawn in green
- Bounding boxes in red
- Shape labels (if classification enabled)
- Count of detected shapes

---

## 📊 Results

### contours_basic.py
- Detects all closed contours in image
- Filters by minimum area (e.g., >100 pixels)
- Visual feedback with colored overlays

### detect_rectangles.py
- Specialized for rectangular objects
- Aspect ratio filtering (0.8 - 1.2 for squares)
- Rotation-invariant detection

---

## 🎓 Key Learnings

1. **Edge Detection is Critical:** Clean edges → accurate contours
2. **Filtering Prevents False Positives:** Area/perimeter thresholds reduce noise
3. **Approximation Simplifies Shapes:** `approxPolyDP` reduces vertices
4. **Classical CV Still Relevant:** Fast, interpretable, no training required

---

## 🔬 Technical Concepts

### Canny Edge Detection
```
1. Gaussian blur to reduce noise
2. Calculate gradients (Sobel operator)
3. Non-maximum suppression (thin edges)
4. Hysteresis thresholding (connect edges)
```

### Contour Approximation
```python
epsilon = 0.02 * cv2.arcLength(contour, True)
approx = cv2.approxPolyDP(contour, epsilon, True)
vertices = len(approx)
# vertices == 4 → rectangle/square
# vertices > 6 → circle (many small segments)
```

---

## 💡 Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| **Shadows create extra contours** | Adaptive thresholding instead of fixed |
| **Curved shapes misclassified** | Increased epsilon in approxPolyDP |
| **Small noise detected** | Minimum area threshold (>500px²) |
| **Overlapping shapes** | Contour hierarchy analysis |

---

## 🚀 Future Enhancements

- [ ] Add circle detection using Hough Transform
- [ ] Implement shape classification ML model
- [ ] Handle rotated rectangles (minAreaRect)
- [ ] Multi-scale detection (image pyramid)
- [ ] Real-time webcam shape detection

---

## 🛠️ Skills Demonstrated

- Classical computer vision (no ML required)
- Image preprocessing pipeline
- Geometric analysis and filtering
- Algorithm parameter tuning
- OpenCV fundamentals

---

*Project Status: ✅ Complete*  
*Last Updated: November 2025*
