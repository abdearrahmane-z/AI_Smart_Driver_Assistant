import cv2
import numpy as np

class LaneMethods:
    def __init__(self,):
        self.__ROI = None


    def processIMG(self,image, decalage = 0):
        img = cv2.resize(image, (854, 480))  # resize image
        height, width, _ = img.shape  # get shape
        bgr = [0, 0, 0]  # init bgr channel
        # process3 channel blue , green, red
        for i in range(3):
            points = np.array([[[150 + decalage, height], [750 + decalage, height], [510 + decalage, 320],
                                [320 + decalage, 320]]])  # init point ROI
            mask = np.zeros_like(img[:, :, i])  # init mask of zeros  "black"
            matchColor = 255  # color OI
            cv2.fillPoly(mask, points, matchColor)  # drow roi in mask
            bgr[i] = cv2.bitwise_and(img[:, :, i], mask)  # get roi
        self.__ROI = cv2.merge([bgr[0], bgr[1], bgr[2]])  # merge 3 channel
        croped = self.__ROI[320:height, 150 + decalage:750 + decalage]  # crobed roi
        return croped

    def prediction(roiself, model, roi):
        if roi is not None:
            imgReshped = roi.reshape(1, 600, 160, 3)  # reshape add deep
            input = imgReshped / 255  # normalization
            p = model.predict(input)  # predict
            return np.argmax(p)  # get index of max value