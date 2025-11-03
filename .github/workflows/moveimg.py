import cv2
import numpy as np

img = cv2.imread(r"C:\Users\ANIKET\Downloads\image1.jpg")
h, w = img.shape[:2]
tx, ty = 100, 50
matrix = np.float32([[1, 0, tx], [0, 1, ty]])
translated = cv2.warpAffine(img, matrix, (w, h))
cv2.imshow("Translated", translated)
cv2.waitKey(0)
cv2.destroyAllWindows()
