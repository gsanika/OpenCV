import cv2

cap = cv2.VideoCapture(0)

while True:
    r, frame = cap.read()
    if r:
        frame = cv2.resize(frame, (500, 500))
        cv2.imshow("My Creation", frame)

        # Wait for key press (1 ms delay)
        if cv2.waitKey(0) & 0xFF == ord('q'):   # Press 'q' to quit
            break
    else:
        break

cap.release()
cv2.destroyAllWindows()
