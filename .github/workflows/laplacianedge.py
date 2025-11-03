import cv2

img = cv2.imread(r"C:\Users\ANIKET\Downloads\image1.jpg", cv2.IMREAD_GRAYSCALE)

lap = cv2.Laplacian(img, cv2.CV_64F)
cv2.imshow("Laplacian", lap)
cv2.waitKey(0)
cv2.destroyAllWindows()
