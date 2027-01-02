import time
import cv2
import mediapipe as mp
from gestures import detect_gesture
from smoothing import Debouncer, Smoother

vision = mp.tasks.vision

options = vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_path="models/hand_landmarker.task"),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1,
)

CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20), (0, 17),
]

smoother = Smoother()
debouncer = Debouncer()
camera = cv2.VideoCapture(0)
start = time.perf_counter()
previous = start

with vision.HandLandmarker.create_from_options(options) as landmarker:
    while True:
        ok, frame = camera.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp = int((time.perf_counter() - start) * 1000)
        result = landmarker.detect_for_video(image, timestamp)
        if not result.hand_landmarks:
            smoother.reset()
            debouncer.update("Unknown")

        height, width = frame.shape[:2]
        for hand in result.hand_landmarks:
            points = [(int(p.x * width), int(p.y * height)) for p in hand]
            for a, b in CONNECTIONS:
                cv2.line(frame, points[a], points[b], (0, 255, 0), 2)
            for point in points:
                cv2.circle(frame, point, 4, (0, 0, 255), -1)
            for number, point in enumerate(points):
                cv2.putText(frame, str(number), point,
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)            
            name, confidence = detect_gesture(points)
            stable = debouncer.update(name)
            label = f"{stable} {confidence:.0%}" if name == stable != "Unknown" else stable
            cv2.putText(frame, label, (10, 70),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            tip = smoother.update(points[8])
            cv2.circle(frame, tip, 10, (255, 0, 255), 2)
            
        now = time.perf_counter()
        fps = 1 / (now - previous)
        previous = now
        cv2.putText(frame, f"FPS: {fps:.0f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        cv2.imshow("Hand tracking", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

camera.release()
cv2.destroyAllWindows()