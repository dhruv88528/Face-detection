import cv2

face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

img = cv2.imread("download.jpeg")
face_roi = face_detector.detectMultiScale(img, 1.2, 4)

print(face_roi)

for (x, y, w, h) in face_roi:
    cv2.rectangle(img, (x, y), (x+h, y+w), (20, 121, 12), 3)
    cv2.putText(img, "")
cv2.imshow("Image", img)

cv2.waitKey(0)




