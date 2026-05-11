import numpy as np, cv2
img = cv2.imread('../images/sample.jpg', 0)
f = np.fft.fft2(img)
fshift = np.fft.fftshift(f)
kernel = np.ones((5,5)) / 25
H = np.fft.fft2(kernel, s=img.shape)
restored = fshift / (H + 1e-5)
img_back = np.abs(np.fft.ifft2(restored))
cv2.imshow("Restored", img_back.astype('uint8'))
cv2.waitKey(0)
cv2.destroyAllWindows()