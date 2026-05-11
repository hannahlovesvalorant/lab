import cv2
img = cv2.imread('../images/sample.jpg')
cv2.imwrite('../images/compressed.png', img, [int(cv2.IMWRITE_PNG_COMPRESSION), 0])