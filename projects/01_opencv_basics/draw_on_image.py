import cv2

# Load image
img = cv2.imread("me.jpg")   # image must exist in the same folder

# Draw a rectangle and text
cv2.rectangle(img, (50, 50), (250, 250), (0, 255, 0), 2)
cv2.putText(img, "Hello AI!", (60, 45), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

# Show result
cv2.imshow("Result", img)

# Wait until a key is pressed, then close window
cv2.waitKey(0)
cv2.destroyAllWindows()
# This script loads an image, draws a rectangle and text on it, and displays the result.