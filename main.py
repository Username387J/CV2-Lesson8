import cv2
import os

haarFile="/Users/joshdi/Documents/Jetlearn/OpenCV/Lesson8/haarcascade_frontalface_default.xml"
datasets="/Users/joshdi/Documents/Jetlearn/OpenCV/Lesson8/datasets"

subdata="joshua"
#create a subfolder
path=os.path.join(datasets,subdata)
if not os.path.isdir(path):
    os.mkdir(path)


faceCascade=cv2.CascadeClassifier(haarFile)
#0 is the input camera
webcam=cv2.VideoCapture(0)
(width,height)=(130,100)

i=1
while i<=30:
    (ret,img)=webcam.read()
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    faces=faceCascade.detectMultiScale(gray,1.3,4)
    print(faces)

    for (x,y,w,h) in faces:
        cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
        face=gray[y:y+h,x:x+w]
        faceResize=cv2.resize(face,(width,height))
        cv2.imwrite('% s/% s.png'%(path,i),faceResize)
    i=i+1

    cv2.imshow("Faces",img)

    key = cv2.waitKey(0)
    if key==27:
        break
