"""
created in: 26/06/2023
updated on: 05/05/2026
Zorgui Abdearrahmane
email: zorguiabdarrahmen@gmail.com
"""

"""
This is the main system.

 # This project can be run on a Raspberry Pi.

For more information, please contact us.
"""


# import library
import cv2

# import systems
from systems.alarmSystem.alarm import Alarm
from systems.DrowsinesSystem.drowsinesssystem import DrowsinessSystem
from systems.DistractionSystem.distractionsystem import DistractionSystem
from systems.laneSystem.laneSystem import LaneTrackingSystem
# from systems.V2N.V2Nsystem import V2NSystem
# from systems.v2vSystem.v2vSystem import  V2VSystem
# from systems.sensorSystem.sensorSystem import SensorSystem
# from systems.LCD_ToSystemsControl.Setting import Setting






try:
    # ********************************  init part  ***************************************
    alarm = Alarm()  # init alarm
    drowsiness = DrowsinessSystem() # init Drowsiness System
    distraction = DistractionSystem()
    lane = LaneTrackingSystem()  # init lane system
    # setting = Setting()  # init device setting

    # init camera port
    cap = cv2.VideoCapture(0)  # driver Cam
    cap2 = cv2.VideoCapture("videos/vid2Dz.mp4")  # Road cam

    # init variables:
    # ************************************************************************************

    # --------------------------------  run code  ----------------------------------------
    while cap.isOpened():
        _, driver = cap.read() # read from driver cam
        ret, road = cap2.read() # read from road cam
        if not ret:
            cap2 = cv2.VideoCapture("videos/vid2Dz.mp4")
            continue

        drowsiness.start_drowsiness(driver)  # start Drowsiness system
        distraction.start_Distraction(driver) # start Distraction system
        lane.start_lane(road)  # start Lane tracking system

        driver = cv2.flip(driver, 1)
        drowsiness.show_result(driver) # show result Drowsiness system
        distraction.show_result(driver) # show result Distraction system
        road = cv2.resize(road, (854, 480))
        lane.show_result(road)  # show result Lane tracking system

        # Alarm ------------------
        if drowsiness.result["alert"]: alarm.Play("sounds/alarm01.mp3")
        if distraction.alert and lane.alert: alarm.Play("sounds/alarm01.mp3")



        cv2.imshow("driver", driver)
        cv2.imshow("road", road)


        if cv2.waitKey(25) & 0xFF == 27:
            break
    # ------------------------------------------------------------------------------------

    # close and clear
    cap.release()
    # cap2.release()
    cv2.destroyAllWindows()
except Exception as e:
    print(e)
