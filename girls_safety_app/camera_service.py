try:
    import cv2  # type: ignore
except ImportError as e:
    raise ImportError("OpenCV is required. Install it with: pip install opencv-python") from e


def capture_photo():
    cam = cv2.VideoCapture(0)

    result, image = cam.read()

    if result:
        cv2.imwrite("evidence.jpg", image)

    cam.release()