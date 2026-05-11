import cv2
import matplotlib.pyplot as plt
img = cv2.imread('../images/sample.jpg', 0)
plt.hist(img.ravel(), 256, [0,256])
plt.show()
eq = cv2.equalizeHist(img)
cv2.imshow("Original", img)
cv2.imshow("Equalized", eq)
cv2.waitKey(0)
cv2.destroyAllWindows()