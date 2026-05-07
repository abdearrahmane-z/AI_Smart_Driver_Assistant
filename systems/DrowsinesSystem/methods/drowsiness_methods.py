from time import time, sleep
from methods.globalFunction import saveData


class DrowsinessMethods:
    def __init__(self):
        self.__start_Time = 0
        self.__is_yawning = False
        self.__number_of_yawn = 0
         #
        self.__start_Time2 = 0
        self.__is_sleeping = False
        self.__is_counted = False
        self.__sleep_duration = 0
        self.__number_sleep_detected = 0
        #
        self.__start_Time3 = 0
        self.__in_monitoring = False
        self.__is_fatigue = False

    def yawnDetect(self, mouthRatio, threshold=2):
        """
        :param mouthRatio: float, the mouth ratio
        :param threshold: float, default = 2 second , the duration of yawning , to counted it as a yawn
        """

        if mouthRatio > 70 and not self.__is_yawning:  # si start yawning
            self.__is_yawning = True
            self.__start_Time = time()  # start yawning moment
        elif mouthRatio < 55 and self.__is_yawning:  # si stop yawning
            self.__is_yawning = False
            if (time() - self.__start_Time) >= threshold:  # si yawning time is great of $yawn_duration
                self.__number_of_yawn += 1  # augmented number of yawn
                self.__start_Time = 0  # reset start time
        return self.__number_of_yawn


    def sleep_detect(self,eyes_ration, threshold=1.4):
        """
        :param eyes_ration: float, the eyes ratio
        :param threshold: float,default = 1.4 second,  the sleep duration , to counted it as drowsiness
        :return: sleep duration,  number of drowsiness detected
        """

        if eyes_ration < 10 and not self.__is_sleeping:
            self.__is_sleeping = True
            self.__is_counted = False
            self.__start_Time2 = time()
        if eyes_ration > 12 and self.__is_sleeping:
            self.__is_sleeping = False
            self.__start_Time2 = 0
            self.__sleep_duration = 0

        if self.__is_sleeping:
            self.__sleep_duration = time() - self.__start_Time2
            if self.__sleep_duration > threshold and not self.__is_counted:
                self.__is_counted = True
                self.__number_sleep_detected += 1

        return self.__sleep_duration, self.__number_sleep_detected



    def drowsy_detect(self, threshold_time, yawn_times_threshold, sleep_times_threshold):
        """
        :param threshold_time: int, the monitoring time
        :param yawn_times_threshold: float, the yawn duration (in seconds), to counted it as drowsiness
        :param sleep_times_threshold: float, the sleep duration ,(in seconds), to counted it as drowsiness
        :return: bool, is fatigue
        """
        # print("m: ",self.__in_monitoring," t: ",time()-self.__start_Time3," S: ", self.__number_sleep_detected, " f:", self.__is_fatigue)
        if not self.__in_monitoring:
            self.__start_Time3 = time()
            self.__in_monitoring = True
        elif (time() - self.__start_Time3) > (threshold_time * 60):
            # --- save data logs ---
            saveData(file_key="yawnFile", data=[self.__number_of_yawn, self.__is_fatigue, threshold_time])
            saveData(file_key="sleepFile", data=[self.__number_sleep_detected, self.__is_fatigue, threshold_time])
            # -- reset data
            self.__in_monitoring = False
            self.__is_fatigue = False
            self.__start_Time3 = 0
            self.__number_of_yawn = 0
            self.__number_sleep_detected = 0


        if self.__number_sleep_detected > sleep_times_threshold or self.__number_of_yawn > yawn_times_threshold:
            self.__is_fatigue = True

        return self.__is_fatigue






















