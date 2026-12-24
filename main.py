import cv2

camera = cv2.VideoCapture(0)

while True: 
    ok, frame = camera.read()
    if not ok:
        print("Cant read from camera")
        break

    frame = cv2.flip(frame, 1)
    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()