# import cv2



import cv2

face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye_tree_eyeglasses.xml")

capture = cv2.VideoCapture(1)
while True:
    isTrue, frame = capture.read()

    roi = face_detector.detectMultiScale(frame, 1.2, 3)
    print(roi)
    
    for (x, y, w, h) in roi:
        cv2.rectangle(frame, (x, y) , (x + w, y + h), (20, 121, 12), 3)

    cv2.putText(frame, text = f"number of persons: {len(roi)}", org = (20, 20), fontFace = 1, fontScale = 1.1, color = (20, 240, 98), thickness = 2)    
    cv2.imshow("Video Frame", frame)

    if cv2.waitKey(20) & 0xff == ord('w'):
        break