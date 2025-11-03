import cv2

cap = cv2.VideoCapture(r"C:\Users\ANIKET\Downloads\Session 3 - STO (Part 3).mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.resize(frame, (500, 500))
    cv2.imshow("Video", frame)
    if cv2.waitKey(4) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
