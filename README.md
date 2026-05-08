# 🎥 OpenCV - Computer Vision Projects

> **Image & Video Processing with OpenCV** — Real-time computer vision applications including face detection, object recognition, and image transformations.

![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-purple?style=flat-square)

---

## 📌 About

This repository contains a comprehensive collection of OpenCV projects demonstrating image processing, video analysis, and real-time computer vision applications. Includes face detection, object tracking, image filters, and more.

---

## 🎯 Features

- 📸 **Image Processing** — Filters, transformations, enhancements
- 😊 **Face Detection** — Real-time face and feature detection
- 🎯 **Object Detection** — Identifying and tracking objects
- 🎬 **Video Processing** — Frame manipulation and analysis
- 🔍 **Edge Detection** — Canny, Sobel edge algorithms
- 🌈 **Color Space Conversion** — RGB, HSV, Grayscale
- 📐 **Geometric Transformations** — Rotation, scaling, perspective
- 🎨 **Image Enhancement** — Brightness, contrast, histogram equalization
- ⏱️ **Real-time Processing** — Live webcam feeds
- 📊 **Performance Optimization** — Fast processing with GPU support

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.8+** | Core language |
| **OpenCV 4.0+** | Computer vision library |
| **NumPy** | Numerical operations |
| **Matplotlib** | Visualization |
| **Jupyter** | Interactive development |

---

## 📚 Projects Included

### 📸 Image Processing
- Image Read/Write
- Image Filtering (Blur, Gaussian, Median)
- Edge Detection (Canny, Sobel, Laplacian)
- Histogram Equalization
- Image Thresholding
- Morphological Operations

### 😊 Face Detection & Recognition
- Haar Cascade Face Detection
- Face Landmarks Detection
- Facial Expression Analysis
- Real-time Webcam Detection
- Face Counting

### 🎯 Object Detection & Tracking
- Shape Detection (Circles, Rectangles, Contours)
- Object Tracking
- Contour Detection
- Boundary Approximation
- Motion Detection

### 🎬 Video Processing
- Video Reading & Writing
- Frame Extraction
- Video Effects
- Motion Analysis
- Background Subtraction

### 🌈 Color & Histogram
- Color Space Conversions
- Histogram Analysis
- Color Detection
- Skin Detection
- Color Clustering

---

## ⚙️ Installation

### Prerequisites
- Python 3.8+
- Webcam (for real-time applications)
- pip

### 1. Clone Repository
```bash
git clone https://github.com/gsanika/OpenCV.git
cd OpenCV
```

### 2. Create Virtual Environment
```bash
python -m venv cv_env
source cv_env/bin/activate        # Mac/Linux
cv_env\Scripts\activate           # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 📋 Requirements

```
opencv-python>=4.5.0
numpy>=1.21.0
matplotlib>=3.4.0
jupyter>=1.0.0
pillow>=8.0.0
```

---

## 📂 Project Structure

```
OpenCV/
├── basics/
│   ├── read_write_images.py
│   ├── image_properties.py
│   └── drawing_shapes.py
├── filtering/
│   ├── blur_filters.py
│   ├── edge_detection.py
│   └── morphological_ops.py
├── face_detection/
│   ├── face_detection.py
│   ├── face_landmarks.py
│   └── real_time_faces.py
├── object_detection/
│   ├── contour_detection.py
│   ├── shape_detection.py
│   └── object_tracking.py
├── video_processing/
│   ├── video_read.py
│   ├── motion_detection.py
│   └── background_subtraction.py
├── color_space/
│   ├── color_conversion.py
│   ├── histogram.py
│   └── skin_detection.py
├── cascades/           # Haar cascade files
├── images/            # Sample images
├── videos/            # Sample videos
├── requirements.txt
└── README.md
```

---

## 🚀 Usage

### Image Read & Display
```python
import cv2
import matplotlib.pyplot as plt

# Read image
img = cv2.imread('image.jpg')

# Convert BGR to RGB
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Display
plt.imshow(img_rgb)
plt.show()
```

### Real-time Face Detection
```python
import cv2

# Load cascade classifier
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Capture from webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    # Draw rectangles
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
    cv2.imshow('Face Detection', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

### Edge Detection
```python
import cv2
import numpy as np

# Read image
img = cv2.imread('image.jpg', 0)

# Canny edge detection
edges = cv2.Canny(img, 100, 200)

cv2.imshow('Edges', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

---

## 📊 Common OpenCV Functions

| Function | Purpose |
|----------|---------|
| `cv2.imread()` | Read image file |
| `cv2.imshow()` | Display image |
| `cv2.cvtColor()` | Convert color space |
| `cv2.GaussianBlur()` | Apply Gaussian blur |
| `cv2.Canny()` | Edge detection |
| `cv2.detectMultiScale()` | Object detection |
| `cv2.drawContours()` | Draw contours |
| `cv2.VideoCapture()` | Capture video/webcam |
| `cv2.resize()` | Resize image |
| `cv2.rotate()` | Rotate image |

---

## 🎯 Performance Tips

- Use grayscale for faster processing
- Resize images appropriately
- Use threading for real-time processing
- Optimize cascade classifiers
- Use GPU acceleration if available
- Cache processed frames

---

## 📚 Learning Resources

- [OpenCV Documentation](https://docs.opencv.org/)
- [OpenCV Tutorials](https://docs.opencv.org/master/d9/df8/tutorial_root.html)
- [OpenCV GitHub](https://github.com/opencv/opencv)
- [Real Python - OpenCV](https://realpython.com/face-recognition-with-python/)

---

## 💡 Project Ideas

- License plate recognition
- Traffic sign detection
- Hand gesture recognition
- Pose estimation
- Document scanning
- Barcode detection
- People counting
- Surveillance system

---

## 🤝 Contributing

Contributions welcome! Add:
- New computer vision techniques
- Performance improvements
- Additional examples
- Documentation
- Bug fixes

---

## 📝 License

MIT License - Open source

---

## 📧 Contact

Questions? Email: **galgundesanika@gmail.com**
