from threading import Thread

import cv2
import numpy as np
from keras.models import load_model
from .methods.methodes import LaneMethods

"""
This system was trained using a dataset that includes Algerian roads.

 # The system can detect whether a vehicle is in its lane or out of lane,
   and it can also detect pedestrians or other vehicles in front of the vehicle.
"""
class LaneTrackingSystem:
    def __init__(self, modelPath = "aiModel/laneTrackingModel.h5"):
        self.__lane_methods = LaneMethods()
        self.__labels = ['in Lane', 'out Of Lane', 'passenger', 'vehicle']
        self.__model = load_model(modelPath)
        self.__threadPredict = Thread(target = self.__lane_system, args=(np.array([])))
        self.result = "_"
        self.ROI = None
        self.alert = False

    def __lane_system(self, image):
        classIndex = self.__lane_methods.prediction(self.__model, image)
        self.result = self.__labels[classIndex]
        self.alert = True if self.result != 'in Lane' else False


    def start_lane(self, image):
        self.ROI = self.__lane_methods.processIMG(image)
        if not self.__threadPredict.is_alive():
            self.__threadPredict = Thread(target=self.__lane_system, args=(self.ROI,))
            self.__threadPredict.start()

    def show_result(self, frame):
        font = cv2.FONT_HERSHEY_SIMPLEX
        scale = 1.2
        color = (0, 0, 255)  # BGR format (red color)
        thickness = 2
        h,w,_ = frame.shape
        cv2.putText(frame, self.result, (int(w * 0.4), 30), font, scale, color, thickness)
        return frame
