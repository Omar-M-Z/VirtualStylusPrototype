import numpy as np
import cv2 as cv
import glob
import os

chessboard_size = (9, 6)
frame_size = (1920, 1080)
criteria = (cv.TERM_CRITERIA_EPS + cv.TERM_CRITERIA_MAX_ITER, 30, 0.001)

def calibrate_cam():
    # preparing object points
    objp = np.zeros((chessboard_size[0] * chessboard_size[1], 3), np.float32)
    objp[:,:2] = np.mgrid[0:chessboard_size[0],0:chessboard_size[1]].T.reshape(-1,2)

    # arrays to store object and images points
    obj_points = []
    img_points = []

    images = glob.glob('./calibration_photos/*.png')
    print("Calibrating camera . . .")
    # iterating over all image
    for fname in images:
        print(fname)
        img = cv.imread(fname)
        gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

        ret, corners = cv.findChessboardCorners(gray, chessboard_size, None)

        if ret:
            obj_points.append(objp)

            corners2 = cv.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
            img_points.append(corners2)

            cv.drawChessboardCorners(img, chessboard_size, corners2, ret)
            #cv.imshow('img', img)

    cv.destroyAllWindows()
    print("Finished calibrating camera")
    return cv.calibrateCamera(obj_points, img_points, frame_size, None, None)