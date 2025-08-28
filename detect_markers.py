import cv2 as cv
import cv2.aruco as aruco

aruco_dict = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_50)
parameters = aruco.DetectorParameters()
parameters.adaptiveThreshWinSizeMin = 3
parameters.adaptiveThreshWinSizeMax = 23
parameters.adaptiveThreshWinSizeStep = 10
parameters.adaptiveThreshConstant = 5
parameters.minMarkerPerimeterRate = 0.02
parameters.maxMarkerPerimeterRate = 5.0
parameters.polygonalApproxAccuracyRate = 0.03
parameters.minCornerDistanceRate = 0.01
parameters.minDistanceToBorder = 1
parameters.cornerRefinementMethod = aruco.CORNER_REFINE_SUBPIX
parameters.errorCorrectionRate = 0.9

def detect_markers(frame):
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    corners, ids, rejected = aruco.detectMarkers(gray, aruco_dict, parameters=parameters)
    return corners, ids