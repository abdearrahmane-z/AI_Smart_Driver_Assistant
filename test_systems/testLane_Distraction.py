from systems.laneSystem.laneSystem import LaneTrackingSystem
from systems.DistractionSystem.distractionsystem import DistractionSystem
import cv2
from systems.alarmSystem.alarm import Alarm




def run_lane_distraction():
    lane = LaneTrackingSystem()  # init lane system
    distr = DistractionSystem()  # init Drowsiness System and set model
    alarm = Alarm()  # init alarm




    cap = cv2.VideoCapture("videos/vid2Dz.mp4")
    cap0 = cv2.VideoCapture(0)


    while cap.isOpened():
        ret, frame1 = cap.read()
        _, frame0 = cap0.read()
        if not ret:
            cap = cv2.VideoCapture("videos/vid2Dz.mp4")
            continue


        distr.start_Distraction(frame0)
        distr.show_result(frame0)

        lane.start_lane(frame1)
        frame1 = cv2.resize(frame1, (854, 480))
        lane.show_result(frame1)

        if distr.alert and lane.alert:
            alarm.Play("sounds/alarm01.mp3")


        cv2.imshow("driver", frame0)

        cv2.imshow("road", frame1)

        if cv2.waitKey(25) & 0xFF == 27:
            break