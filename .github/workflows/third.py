import cv2
import datetime

# Load Haar cascade classifiers
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')

# Start webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot open camera")
    exit()

print("Press 'q' to quit | 's' to save image")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    height, width, _ = frame.shape

    # Face detection
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        # ------------------ EYE DETECTION ------------------
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 10)
        eye_status = "Unknown"

        if len(eyes) >= 2:
            eye_status = "Eyes Open"
        elif len(eyes) == 1:
            eye_status = "Sleepy"
        else:
            eye_status = "Eyes Closed"

        # Display eye status
        cv2.putText(frame, eye_status, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

        # ------------------ SMILE DETECTION ------------------
        smiles = smile_cascade.detectMultiScale(roi_gray, 1.7, 22)
        smile_status = "No Smile"

        for (sx, sy, sw, sh) in smiles:
            smile_width_ratio = sw / w

            if smile_width_ratio > 0.5:
                smile_status = "Big Smile 😀"
            elif smile_width_ratio > 0.3:
                smile_status = "Simple Smile 🙂"
            else:
                smile_status = "No Smile"

            cv2.rectangle(roi_color, (sx, sy), (sx+sw, sy+sh), (0, 255, 255), 2)

        # Display smile status
        cv2.putText(frame, smile_status, (x, y + h + 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    # ------------------ TIMESTAMP ------------------
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    cv2.putText(frame, timestamp, (10, height - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    # Display final output
    cv2.imshow('Real-Time Eye & Smile Detection', frame)

    # Key press options
    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):
        filename = f'snapshot_{datetime.datetime.now().strftime("%Y%m%d_%H%M%S")}.jpg'
        cv2.imwrite(filename, frame)
        print(f"✅ Image saved as {filename}")
    elif key == ord('q'):
        print("👋 Exiting...")
        break

# Release camera and close
cap.release()
cv2.destroyAllWindows()
