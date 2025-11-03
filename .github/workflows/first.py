import cv2

# Initialize webcam (0 = default camera)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # CAP_DSHOW avoids warning on Windows

# Check if camera opened successfully
if not cap.isOpened():
    print("❌ Error: Could not open webcam.")
    exit()

print("✅ Press 'q' to quit the window.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame.")
        break

    # Resize frame for performance (optional)
    frame = cv2.resize(frame, (640, 480))

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Apply Gaussian Blur to reduce noise
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Edge Detection (Canny)
    edges = cv2.Canny(blur, 50, 150)

    # Stack original + edges horizontally
    combined = cv2.hconcat([frame, cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)])

    # Display combined frame
    cv2.imshow("Webcam (Original + Edges)", combined)

    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("👋 Exiting...")
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
