from keras.models import load_model
import numpy as np
import cv2
from threading import Thread
from methods.imagesTrat import face_eye_mouth_detection




class DistractionSystem:
    def __init__(self,modelPath = "aiModel/distractionModel.h5"):
        self.labls = ["front", "left", "right"]
        self.model = load_model(modelPath)
        self.__threadDist = Thread(target=self.__predict_Distraction, args=(np.array([])))
        self.result = "front"
        self.face = np.zeros((145,145))
        self.alert = False

    def __predict_Distraction(self, image):
        _, face, _, _ = face_eye_mouth_detection(image)
        if face is not None:
            resized_face = cv2.resize(np.array(face), (145, 145))
            resized_face_flip = cv2.flip(resized_face, 1)
            self.face = resized_face_flip
            imgReshaped = resized_face.reshape(1, 145, 145, 3)
            y = self.model.predict(imgReshaped)
            p = np.argmax(y)
            self.result = self.labls[p]
        else:
            self.result = "_"
        self.alert = True if self.result == "left" or self.result == "right" else False

    def start_Distraction(self,frame):
        if not self.__threadDist.is_alive():
            self.__threadDist = Thread(target=self.__predict_Distraction, args=(frame,))
            self.__threadDist.start()

    def show_result(self, frame):
        font = cv2.FONT_HERSHEY_SIMPLEX
        scale = 1.2
        color = (0, 0, 255)  # BGR format (red color)
        thickness = 2
        h,w,_ = frame.shape
        cv2.putText(frame, self.result, (int(w * 0.75), 30), font, scale, color, thickness)
        return frame

