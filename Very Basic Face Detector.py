import cv2

face=cv2.CascadeClassifier('C:/Users/pc/AppData/Local/Programs/Python/Python313/Lib/site-packages/cv2/data/haarcascade_frontalface_default.xml')
cap=cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot open webcam")
    exit()

while True:
    ret,frame=cap.read()
    col=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces=face.detectMultiScale(col,scaleFactor=1.1,minNeighbors=5,minSize=(30,30),flags=cv2.CASCADE_SCALE_IMAGE)
    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.putText(frame,'Number of faces detected -> '+str(len(faces)),(20,30),cv2.FONT_HERSHEY_SIMPLEX,0.75,(255,0,0),2)
    cv2.imshow('Live Video',frame)
    if cv2.waitKey(10)==ord('q'):
        break
cap.release()
