# improved_block_count.py
import cv2
import numpy as np

def preprocess(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Contrast limited adaptive histogram equalization (helps uneven lighting)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    gray = clahe.apply(gray)

    # blur to reduce noise
    blur = cv2.GaussianBlur(gray, (5,5), 0)

    # Adaptive threshold (works better under variable lighting)
    th = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                               cv2.THRESH_BINARY_INV, 25, 9)
    # morphological close to join edges of blocks
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (7,7))
    closed = cv2.morphologyEx(th, cv2.MORPH_CLOSE, kernel, iterations=2)
    # small opening to remove tiny blobs
    kernel2 = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
    opened = cv2.morphologyEx(closed, cv2.MORPH_OPEN, kernel2, iterations=1)
    return opened

def filter_and_count(contours, img_area, min_area_ratio=0.0005, max_area_ratio=0.05):
    rects = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < img_area * min_area_ratio:    # remove very small
            continue
        if area > img_area * max_area_ratio:    # ignore extremely large (background)
            continue

        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)

        # keep shapes approximated by 4 points -> likely rectangular
        if len(approx) == 4 and cv2.isContourConvex(approx):
            x,y,w,h = cv2.boundingRect(approx)
            aspect = float(w)/h if h>0 else 0
            # blocks often have aspect near 2:1 or 1.5:1 depending on shot; tune accordingly
            if 0.4 < aspect < 3.0:
                # solidity check: area / convex hull area (reject highly hollow shapes)
                hull = cv2.convexHull(cnt)
                hull_area = cv2.contourArea(hull)
                solidity = float(area) / hull_area if hull_area>0 else 0
                if solidity > 0.4:    # reject very spiky shapes
                    rects.append((x,y,w,h,area))
    return rects

def non_max_suppression(boxes, overlapThresh=0.3):
    # boxes: list of (x,y,w,h,score) where score can be area
    if len(boxes) == 0:
        return []
    boxes = np.array(boxes)
    x1 = boxes[:,0]; y1 = boxes[:,1]
    x2 = boxes[:,0] + boxes[:,2]; y2 = boxes[:,1] + boxes[:,3]
    scores = boxes[:,4].astype(float)
    idxs = np.argsort(scores)  # sort by area (small->large)
    picked = []
    while len(idxs) > 0:
        last = idxs[-1]
        picked.append(last)
        idxs = idxs[:-1]
        if len(idxs) == 0:
            break
        # compute IoU
        xx1 = np.maximum(x1[last], x1[idxs])
        yy1 = np.maximum(y1[last], y1[idxs])
        xx2 = np.minimum(x2[last], x2[idxs])
        yy2 = np.minimum(y2[last], y2[idxs])
        w = np.maximum(0, xx2 - xx1)
        h = np.maximum(0, yy2 - yy1)
        inter = w * h
        area_last = (x2[last] - x1[last]) * (y2[last] - y1[last])
        area_idxs = (x2[idxs] - x1[idxs]) * (y2[idxs] - y1[idxs])
        iou = inter / (area_last + area_idxs - inter + 1e-6)
        idxs = idxs[iou <= overlapThresh]
    return boxes[picked].astype(int).tolist()

if __name__ == "__main__":
    img = cv2.imread("real_blocks.jpg")
    if img is None:
        raise SystemExit("Put real_blocks.jpg in the same folder")
    h, w = img.shape[:2]
    proc = preprocess(img)
    contours, _ = cv2.findContours(proc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    rects = filter_and_count(contours, img_area=w*h, min_area_ratio=0.0008, max_area_ratio=0.06)
    # apply NMS to merge overlapping detections
    rects_nms = non_max_suppression(rects, overlapThresh=0.35)

    out = img.copy()
    for (x,y,wc,hc,area) in rects_nms:
        cv2.rectangle(out, (x,y), (x+wc, y+hc), (0,255,0), 2)

    cv2.imshow("Processed", out)
    cv2.imshow("Preprocessed", proc)
    print("Contours found:", len(contours))
    print("Rects before NMS:", len(rects))
    print("Rects after NMS (estimated blocks):", len(rects_nms))
    cv2.waitKey(0)
    cv2.destroyAllWindows()
# This script improves block detection by using adaptive thresholding,
