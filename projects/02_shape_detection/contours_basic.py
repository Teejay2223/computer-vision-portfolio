import cv2

img = cv2.imread("blocks.jpg") # put any image with blocks in this folder

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5,5), 0)
edges = cv2.Canny(blur, 50, 150)

#find contours
contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)


# Draw comtours 
cv2.drawContours(img, contours, -1, (0, 255, 0), 2)

cv2.imshow("edges", edges)
cv2.imshow("contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("total contours detected:", len(contours))
