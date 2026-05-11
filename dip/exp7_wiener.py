import cv2
from scipy.signal import wiener
img = cv2.imread('../images/sample.jpg', 0)
filtered = wiener(img, (5,5))
cv2.imshow("Filtered", filtered.astype('uint8'))
cv2.waitKey(0)
cv2.destroyAllWindows()