import cv2

img = cv2.imread("blocks.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5,5), 0)
edges = cv2.Canny(blur, 50, 150)

contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

rect_count = 0

for cnt in contours:
    # Approximate shape
    approx = cv2.approxPolyDP(cnt, 0.02 * cv2.arcLength(cnt, True), True)

    # If shape has 4 corners → rectangle
    if len(approx) == 4:
        rect_count += 1
        cv2.drawContours(img, [approx], -1, (0,255,0), 2)

cv2.imshow("Blocks Detected", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

print("Detected rectangles:", rect_count)
