from systems.DistractionSystem.distractionsystem import DistractionSystem
import cv2


def run_distraction_system():
    distr = DistractionSystem("aiModel/distractionModel.h5")  # init Drowsiness System

    cap = cv2.VideoCapture(0)

    while cap.isOpened():
        ret, frame = cap.read()

        distr.start_Distraction(frame)
        cv2.imshow("roi",distr.face)
        #
        distr.show_result(frame)
        cv2.imshow("img", frame)

        if cv2.waitKey(35) & 0xFF == 27:
            break
