import cv2 as cv
import cv2.aruco as aruco
import numpy as np

# returning rvecs in (3, 1) and tvecs in (4, 1) homogenous
def get_homogenous_coordinates_cam_space(corners, camera_matrix, dist, marker_size, frame, object):
    marker_rvecs, marker_tvecs, _ = aruco.estimatePoseSingleMarkers(corners, marker_size, camera_matrix, dist)

    cv.drawFrameAxes(frame, camera_matrix, dist, marker_rvecs, marker_tvecs, 2)

    marker_rvecs = marker_rvecs[0][0].reshape(3, 1)
    marker_tvecs = marker_tvecs[0][0].reshape(3, 1)
    marker_tvecs = np.vstack((marker_tvecs, [[1]]))

    if object == "stylus":
        # creating a linear transformation to take the marker to origin, and identity rotation
        marker_rotation_matrix, _ = cv.Rodrigues(marker_rvecs)
        row4 = np.array([[0, 0, 0]])
        marker_transformation_matrix = np.vstack((marker_rotation_matrix, row4))
        marker_transformation_matrix = np.hstack((marker_transformation_matrix, marker_tvecs))
        inverse_marker_transformation_matrix = np.linalg.inv(marker_transformation_matrix)

        # getting the point exactly 10cm below in marker space
        marker_tvecs = inverse_marker_transformation_matrix @ marker_tvecs
        marker_tvecs = marker_tvecs - np.array([[0], [12], [0], [0]])

        # going back to camera space
        marker_tvecs = marker_transformation_matrix @ marker_tvecs

        display_tvecs = marker_tvecs[:-1].reshape(1, 1, 3)
        cv.drawFrameAxes(frame, camera_matrix, dist, marker_rvecs, display_tvecs, 2)

    return marker_rvecs, marker_tvecs

def transform_pose(paper_rvecs, paper_tvecs, stylus_rvecs, stylus_tvecs):
    paper_rotation_matrix, _ = cv.Rodrigues(paper_rvecs)
    row4 = np.array([[0, 0, 0]])
    paper_transformation_matrix = np.vstack((paper_rotation_matrix, row4))
    paper_transformation_matrix = np.hstack((paper_transformation_matrix, paper_tvecs))

    inverse_paper_transformation_matrix = np.linalg.inv(paper_transformation_matrix)
    new_paper_tvecs = inverse_paper_transformation_matrix @ paper_tvecs
    new_stylus_tvecs = inverse_paper_transformation_matrix @ stylus_tvecs
    return paper_rvecs, new_paper_tvecs, stylus_rvecs, new_stylus_tvecs
