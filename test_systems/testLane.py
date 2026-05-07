from systems.laneSystem.laneSystem import LaneTrackingSystem
import cv2


def run_lane_tracking():
    lane = LaneTrackingSystem()  # init lane system
    cap = cv2.VideoCapture("videos/vid2Dz.mp4")





    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            cap = cv2.VideoCapture("videos/vid2Dz.mp4")
            continue

        lane.start_lane(frame)
        frame = cv2.resize(frame, (854, 480))
        lane.show_result(lane.ROI)
        # h,w,_ = frame.shape
        # cv2.putText(frame, lane.result[0], (int(w/2)-50, 50), font, scale, color, thickness)
        cv2.imshow("road", lane.ROI)

        if cv2.waitKey(25) & 0xFF == 27:
            break