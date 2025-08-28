import pygame
from calibrate_cam import calibrate_cam
from detect_markers import detect_markers
from estimate_pose import *

# calibrating camera
ret, mtx, dist, rvecs, tvecs = calibrate_cam()

# setting up video capture
cap = cv.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

# setting up pygame
pygame.init()
screen = pygame.display.set_mode((640, 640))

# drawing to the screen
last_coord = None

# main loop
while True:
    # capturing video
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # getting corners of IDs
    calculate_pos = True
    corners, ids = detect_markers(frame)
    if ids is not None and len(ids) == 2:
        if ids[0][0] == 11:
            paper_corners = corners[0]
            stylus_corners = corners[1]
        else:
            paper_corners = corners[1]
            stylus_corners = corners[0]
    else: # stylus and/or paper not found
        calculate_pos = False

    # only running this if necessary aruco markers were found
    if calculate_pos:
        # get the translation and rotation vectors of both the stylus and the paper in (3, 1) shape
        paper_rvecs, paper_tvecs = get_homogenous_coordinates_cam_space([paper_corners], camera_matrix=mtx, dist=dist, marker_size=3.5, frame=frame, object="paper")
        stylus_rvecs, stylus_tvecs = get_homogenous_coordinates_cam_space([stylus_corners], camera_matrix=mtx, dist=dist, marker_size=4, frame=frame, object="stylus")

        # transforming vectors into paper space
        paper_rvecs, paper_tvecs, stylus_rvecs, stylus_tvecs = transform_pose(paper_rvecs=paper_rvecs, paper_tvecs=paper_tvecs, stylus_rvecs=stylus_rvecs, stylus_tvecs=stylus_tvecs)

        coord = (stylus_tvecs[0][0], stylus_tvecs[1][0])
        coord = (abs(coord[0] * 10), abs(coord[1]) * 10)
        if stylus_tvecs[2][0] < 0.5:
            pygame.draw.rect(screen, (0, 0, 255), (coord[0], coord[1], 5, 5))

    # displays
    frame_display = cv.flip(frame, 1)
    cv.imshow("Live Webcam Feed", frame_display)
    pygame.display.flip()

    # quitting out of pygame and live feed
    if cv.waitKey(1) & 0xFF == ord('q'):
        print("quitting app from live feed")
        break
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print("quitting app from pygame window")
            break

pygame.quit()