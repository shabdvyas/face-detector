"""Face Detector — by Shabd Vyas. Needs: pip install opencv-python"""
import sys

def detect(image_path):
    try:
        import cv2
    except ImportError:
        print("Install first: pip install opencv-python"); return
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    faces = cascade.detectMultiScale(gray, 1.1, 4)
    print(f"Faces found: {len(faces)}")
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.imwrite("faces_detected.jpg", img)
    print("Saved: faces_detected.jpg")

if __name__ == "__main__":
    detect(sys.argv[1] if len(sys.argv) > 1 else "photo.jpg")
