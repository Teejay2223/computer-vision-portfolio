"""
Color-Based Object Tracker
--------------------------
This builds on your existing knowledge:
- Uses camera (like test_camera.py)
- Finds contours (like contours_basic.py)
- Draws on frames (like draw_on_image.py)

NEW CONCEPTS:
- HSV color space (better than BGR for color detection)
- Trackbars for tuning (interactive parameter adjustment)
- Object centroid tracking

HOW TO USE:
1. Run the script
2. Adjust trackbars to isolate the color you want to track
3. Watch the object get detected with a bounding box and trail!
"""

import cv2
import numpy as np
from collections import deque

# Store the trail of the object (last 32 positions)
trail_points = deque(maxlen=32)

def nothing(x):
    """Dummy function for trackbar callbacks"""
    pass

def create_trackbars():
    """Create a window with HSV range trackbars"""
    cv2.namedWindow("HSV Tuner")
    
    # Default values for detecting blue objects (adjust for your object)
    cv2.createTrackbar("L-H", "HSV Tuner", 100, 180, nothing)  # Lower Hue
    cv2.createTrackbar("L-S", "HSV Tuner", 50, 255, nothing)   # Lower Saturation
    cv2.createTrackbar("L-V", "HSV Tuner", 50, 255, nothing)   # Lower Value
    cv2.createTrackbar("U-H", "HSV Tuner", 130, 180, nothing)  # Upper Hue
    cv2.createTrackbar("U-S", "HSV Tuner", 255, 255, nothing)  # Upper Saturation
    cv2.createTrackbar("U-V", "HSV Tuner", 255, 255, nothing)  # Upper Value

def get_hsv_range():
    """Get current HSV range from trackbars"""
    l_h = cv2.getTrackbarPos("L-H", "HSV Tuner")
    l_s = cv2.getTrackbarPos("L-S", "HSV Tuner")
    l_v = cv2.getTrackbarPos("L-V", "HSV Tuner")
    u_h = cv2.getTrackbarPos("U-H", "HSV Tuner")
    u_s = cv2.getTrackbarPos("U-S", "HSV Tuner")
    u_v = cv2.getTrackbarPos("U-V", "HSV Tuner")
    
    lower = np.array([l_h, l_s, l_v])
    upper = np.array([u_h, u_s, u_v])
    return lower, upper

def find_colored_object(mask):
    """Find the largest contour in the mask"""
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    if len(contours) == 0:
        return None, None, None
    
    # Get the largest contour (assuming it's our object)
    largest_contour = max(contours, key=cv2.contourArea)
    area = cv2.contourArea(largest_contour)
    
    # Ignore very small contours (noise)
    if area < 500:
        return None, None, None
    
    # Get bounding box
    x, y, w, h = cv2.boundingRect(largest_contour)
    
    # Calculate centroid
    M = cv2.moments(largest_contour)
    if M["m00"] != 0:
        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])
    else:
        cx, cy = x + w//2, y + h//2
    
    return (x, y, w, h), (cx, cy), area

def draw_info(frame, bbox, centroid, area):
    """Draw detection info on frame"""
    if bbox is None:
        cv2.putText(frame, "No object detected", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        return
    
    x, y, w, h = bbox
    cx, cy = centroid
    
    # Draw bounding box
    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
    # Draw centroid
    cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
    
    # Draw crosshair
    cv2.line(frame, (cx-10, cy), (cx+10, cy), (0, 255, 255), 2)
    cv2.line(frame, (cx, cy-10), (cx, cy+10), (0, 255, 255), 2)
    
    # Display info
    cv2.putText(frame, f"Area: {area:.0f}", (x, y-10),
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    cv2.putText(frame, f"Pos: ({cx}, {cy})", (10, 30),
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # Add centroid to trail
    trail_points.append((cx, cy))

def draw_trail(frame):
    """Draw the trail of the object"""
    for i in range(1, len(trail_points)):
        # Make trail fade (older points are more transparent)
        thickness = int(np.sqrt(32 / float(i + 1)) * 2.5)
        cv2.line(frame, trail_points[i-1], trail_points[i], 
                (255, 0, 255), thickness)

def main():
    """Main tracking loop"""
    # Open camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Cannot open camera")
        return
    
    # Create trackbars
    create_trackbars()
    
    print("=" * 50)
    print("COLOR OBJECT TRACKER")
    print("=" * 50)
    print("Instructions:")
    print("1. Adjust HSV trackbars to isolate your colored object")
    print("2. The mask window shows what's being detected (white)")
    print("3. Move the object to see the trail!")
    print("\nHSV Cheat Sheet:")
    print("  Red: H=0-10 or 160-180")
    print("  Green: H=40-80")
    print("  Blue: H=100-130")
    print("  Yellow: H=20-40")
    print("\nPress 'q' to quit")
    print("=" * 50)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Flip for mirror effect (more intuitive)
        frame = cv2.flip(frame, 1)
        
        # Convert to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Get HSV range from trackbars
        lower, upper = get_hsv_range()
        
        # Create mask
        mask = cv2.inRange(hsv, lower, upper)
        
        # Clean up mask (remove noise)
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Find object
        bbox, centroid, area = find_colored_object(mask)
        
        # Draw on frame
        draw_info(frame, bbox, centroid, area)
        draw_trail(frame)
        
        # Show windows
        cv2.imshow("Camera", frame)
        cv2.imshow("Mask", mask)
        
        # Quit on 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
