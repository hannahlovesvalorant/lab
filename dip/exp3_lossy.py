import cv2
img = cv2.imread('../images/sample.jpg')
cv2.imwrite('../images/compressed.jpg', img, [int(cv2.IMWRITE_JPEG_QUALITY), 30])