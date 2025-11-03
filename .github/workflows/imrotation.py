import cv2

img = cv2.imread(r"C:\Users\ANIKET\Downloads\image1.jpg")
(h, w) = img.shape[:2]

# Rotate 90° clockwise
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

cv2.imshow("Rotated", rotated)
center = (w // 2, h // 2)
matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated_custom = cv2.warpAffine(img, matrix, (w, h))

cv2.imshow("45 Degree Rotated", rotated_custom)
cv2.waitKey(0)

cv2.waitKey(0)
cv2.destroyAllWindows()
