from methods.imagesTrat import face_eye_mouth_detection
from .methods.drowsiness_methods import DrowsinessMethods

from threading import Thread
import numpy as np
import cv2


class DrowsinessSystem:
    def __init__(self, monitoring_duration=30, yawn_threshold=1.5, sleep_threshold = 1.2 ,yawn_times_threshold = 5 ,sleep_times_threshold = 5):
        self.__Drowsiness_thread = Thread(target=self.__drowsiness_system, args=(np.array([])))
        self.__monitoringDuration = monitoring_duration
        self.__yawn_threshold = yawn_threshold
        self.__sleep_threshold = sleep_threshold
        self.__yawn_times_threshold = yawn_times_threshold
        self.__sleep_times_threshold = sleep_times_threshold

        self.result = {
            "number_Yawn": 0,
            "number_sleep_detected" :0,
            "sleep_duration" : 0,
            "alert" : False,
            "drowsy":False,
                  }
        self.__methods  = DrowsinessMethods()

    def __drowsiness_system(self, image):
        _, _, eyesRatio, mouthRatio = face_eye_mouth_detection(image)  # process image and get values
        if mouthRatio is not None:
            self.result["number_Yawn"] = self.__methods.yawnDetect(mouthRatio= mouthRatio,threshold= self.__yawn_threshold )
        if eyesRatio is not None:
            self.result["sleep_duration"], self.result["number_sleep_detected"] = self.__methods.sleep_detect(eyes_ration= eyesRatio, threshold= self.__sleep_threshold)
            self.result["alert"] = True if self.result["sleep_duration"] > self.__sleep_threshold else False
        # drowsiness detections
        self.result["drowsy"] = self.__methods.drowsy_detect(threshold_time=self.__monitoringDuration, yawn_times_threshold=self.__yawn_times_threshold, sleep_times_threshold=self.__sleep_times_threshold)



    def start_drowsiness(self,image):
        if not self.__Drowsiness_thread.is_alive():
            self.__Drowsiness_thread = Thread(target=self.__drowsiness_system, args=(image,))
            self.__Drowsiness_thread.start()


    def show_result(self, frame):
        font = cv2.FONT_HERSHEY_SIMPLEX
        scale = 0.5
        thickness = 2
        black = (0, 0, 0)
        white = (255, 255, 255)
        blue = (255, 0, 0)
        green = (0, 255, 0)
        red = (0, 0, 255)

        h, w, _ = frame.shape

        color = red if self.result["sleep_duration"] > self.__sleep_threshold else blue
        color2 = red if self.result["drowsy"] else green


        # print(drowsiness.result["drowsy"])
        cv2.rectangle(frame, (180, h - 16), (10, h - 125), white, -1)
        #
        cv2.putText(frame, str("Drowsy state:"), (10, h - 105), font, scale, black, thickness)
        cv2.rectangle(frame, (120, h - 120), (175, h - 100), color2, -1)
        #
        cv2.putText(frame, str("Drowsiness:"), (10, h - 80), font, scale, black, thickness)
        cv2.rectangle(frame, (120, h - 95), (175, h - 75), color, -1)
        cv2.putText(frame, str(round(self.result["sleep_duration"], 2)), (130, h - 80), font, scale, white,
                    thickness)
        #
        cv2.putText(frame, str("number of sleep:"), (10, h - 55), font, scale, black, 2)
        cv2.putText(frame, str(self.result["number_sleep_detected"]), (148, h - 55), font, scale, black,
                    thickness)
        #
        cv2.putText(frame, str("number of yawn:"), (10, h - 30), font, scale, black, 2)
        cv2.putText(frame, str(self.result["number_Yawn"]), (148, h - 30), font, scale, black, thickness)
        #
        return frame
