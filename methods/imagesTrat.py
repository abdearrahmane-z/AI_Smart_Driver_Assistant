import numpy as np
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

mp_face_detection = mp.tasks.vision.FaceDetector


# Create an FaceLandmarker object.
model_path = 'aiModel/face_landmarker.task'
base_options = python.BaseOptions(model_asset_path=model_path)
FaceLandmarker = vision.FaceLandmarkerOptions(base_options=base_options,
                                       output_face_blendshapes=True,
                                       output_facial_transformation_matrixes=True,
                                       num_faces=1)

# Create an FaceDetector object.
base_options = python.BaseOptions(model_asset_path='aiModel/blaze_face_full_range.tflite')
FaceDetector = vision.FaceDetectorOptions(base_options=base_options)


right_eyePoint = [[33, 133], [163, 161], [145, 159], [154, 157]]  # right eye landmark positions
left_eyePoint = [[263, 362], [390, 388], [374, 386], [381, 384]]  # left eye landmark positions
mouthPoint = [[61, 291], [39, 181], [0, 17], [269, 405]]  # mouth landmark coordinates


def get_face(results, image):
    height, width, _ = image.shape
    bbox_points = {}
    for detection in results.detections:

        bbox = detection.bounding_box
        bbox_points = {
            "x1": bbox.origin_x - 20,
            "y1": bbox.origin_y - 60,
            "x2": bbox.origin_x + bbox.width + 20,
            "y2": bbox.origin_y + bbox.height + 50
        }

    roi = image.copy() [bbox_points["y1"]:bbox_points["y2"], bbox_points["x1"]: bbox_points["x2"]]
    return roi, bbox_points


def distance(p1, p2, w, h):
    ''' Calculate distance between two points
    :param p1: First Point
    :param p2: Second Point
    :param w: frame width
    :param h: frame height
    :return: Euclidean distance between the points. (Using only the x and y coordinates).
    '''

    # convert values normalized to real
    p1x = p1.x * h
    p1y = p1.y * w

    p2x = p2.x * h
    p2y = p2.y * w
    ###########
    # to array
    p1 = np.array([p1x, p1y])
    p2 = np.array([p2x, p2y])

    return (((p1[:] - p2[:]) ** 2).sum()) ** 0.5  # return distance



def eye_aspect_ratio(landmarks, eye, w, h):
    ''' Calculate the ratio of the eye length to eye width.
    :param landmarks: Face Landmarks returned from FaceMesh MediaPipe model
    :param eye: List containing positions which correspond to the eye
    :return: Eye aspect ratio value
    '''
    ##### eye point position #####
    """
        N10   N20   N30
    D0                   D1
        N11   N21   N31
    """
    #############################

    N1 = distance(landmarks[eye[1][0]], landmarks[eye[1][1]], w, h)
    N2 = distance(landmarks[eye[2][0]], landmarks[eye[2][1]], w, h)
    N3 = distance(landmarks[eye[3][0]], landmarks[eye[3][1]], w, h)
    D = distance(landmarks[eye[0][0]], landmarks[eye[0][1]], w, h)
    return (N1 + N2 + N3) / (3 * D)


def mouth_feature(landmarks, w, h):
    ''' Calculate mouth feature as the ratio of the mouth length to mouth width
    :param landmarks: Face Landmarks returned from FaceMesh MediaPipe model
    :return: Mouth feature value
    '''

    N1 = distance(landmarks[mouthPoint[1][0]], landmarks[mouthPoint[1][1]], w, h)
    N2 = distance(landmarks[mouthPoint[2][0]], landmarks[mouthPoint[2][1]], w, h)
    N3 = distance(landmarks[mouthPoint[3][0]], landmarks[mouthPoint[3][1]], w, h)
    D = distance(landmarks[mouthPoint[0][0]], landmarks[mouthPoint[0][1]], w, h)
    return (N1 + N2 + N3) / (3 * D)


def face_eye_mouth_detection(image):
    face, leftEye, rightEye = None, None, None
    face_coordinates = {}
    w, h, _ = image.shape
    eyesRatio, mouthRatio = None, None

    # To improve performance, optionally mark the image as not writeable to
    # pass by reference.

    with vision.FaceLandmarker.create_from_options(FaceLandmarker) as face_mesh:

        image.flags.writeable = False

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image.copy())

        results = face_mesh.detect(mp_image)

        # Draw the face mesh annotations on the image.
        image.flags.writeable = True

        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        # if results is not None :
        if results.face_landmarks:

            landmarks = results.face_landmarks

            with vision.FaceDetector.create_from_options(FaceDetector) as face_detection:

                image.flags.writeable = False
                # image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                results1 = face_detection.detect(mp_image)

                image.flags.writeable = True
                image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

                if results1.detections:
                    face, face_coordinates = get_face(results=results1, image=image)  # get face (roi)
                    # get 2 Eyes aspect ratio values and calcul mean
                    eyesRatio = (eye_aspect_ratio(landmarks[0], right_eyePoint, w, h) * 100 + eye_aspect_ratio(landmarks[0],
                                                                                                            left_eyePoint,                                                                                    w,
                                                                                                            h) * 100) / 2
                    mouthRatio = mouth_feature(landmarks[0], w, h) * 100

    return image, face, eyesRatio, mouthRatio








