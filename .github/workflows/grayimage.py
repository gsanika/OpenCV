import cv2

img = cv2.imread(r"C:\Users\ANIKET\Downloads\image1.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img=cv2.resize(img,(500,500))
gray=cv2.resize(gray,(500,500))
cv2.imshow("Original Image", img)
cv2.imshow("Grayscale Image", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
