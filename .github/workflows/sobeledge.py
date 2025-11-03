import cv2

img = cv2.imread(r"C:\Users\ANIKET\Downloads\image1.jpg", cv2.IMREAD_GRAYSCALE)

sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=5)  # X direction
sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=5)  # Y direction

cv2.imshow("Sobel X", sobelx)
cv2.imshow("Sobel Y", sobely)
cv2.waitKey(0)
cv2.destroyAllWindows()
