import cv2, numpy as np
img = cv2.imread('../images/sample.jpg', 0)
kernel = np.ones((5,5), np.uint8)
cv2.imshow("Erosion", cv2.erode(img, kernel))
cv2.imshow("Dilation", cv2.dilate(img, kernel))
cv2.imshow("Opening", cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel))
cv2.imshow("Closing", cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel))
cv2.waitKey(0)
cv2.destroyAllWindows()