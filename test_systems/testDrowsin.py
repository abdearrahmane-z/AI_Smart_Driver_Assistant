from systems.DrowsinesSystem.drowsinesssystem import DrowsinessSystem
import cv2
from systems.alarmSystem.alarm import Alarm


def run_drowsinessSystem():
    #                                          (5 minutes,       3 yawn,          3 sleep)
    drowsiness = DrowsinessSystem(monitoring_duration=5, yawn_times_threshold = 3, sleep_times_threshold = 3)  # init Drowsiness System
    alarm = Alarm()  # init alarm system

    cap = cv2.VideoCapture(0)



    while cap.isOpened():
        _, frame = cap.read()
        drowsiness.start_drowsiness(frame)  # start Drowsiness Detect
        image = cv2.flip(frame, 1)
        drowsiness.show_result(image)

        if drowsiness.result["alert"]: alarm.Play("sounds/alarm01.mp3")

        cv2.imshow("image", image)


        if cv2.waitKey(35) & 0xFF == 27:
            break
