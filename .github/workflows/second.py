import cv2

# Open webcam (0 = default camera)
cap = cv2.VideoCapture(0)

while True:
    # Read each frame
    ret, frame = cap.read()

    # Check if frame is successfully captured
    if not ret:
        print("Failed to capture frame")
        break

    # Convert frame to grayscale (black & white)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Display original and grayscale video
    cv2.imshow('Original Video', frame)
    cv2.imshow('Black & White Video', gray)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the camera and close all windows
cap.release()
cv2.destroyAllWindows()
