import cv2
import numpy as np

from CameraSystem import CameraSystem
from camera import Camera
from overhead_map import draw_overhead_map
from projection import poject_point

Port_0 = 0
Port_1 = 1 #Ports 0-1 ar for camerasytem 0
Port_2 = 2
Port_3 = 3 #Ports 2-3 ar for camerasytem 1

FOV_horizontal = 0.0 # find exact number form manufaturer
FOV_vertical = 0.0 # find exact number form manufaturer

camera_0 = Camera(Port_0, FOV_horizontal, FOV_vertical)
camera_1 = Camera(Port_1, FOV_horizontal, FOV_vertical)

camera_2 = Camera(Port_2, FOV_horizontal, FOV_vertical)
camera_3 = Camera(Port_3, FOV_horizontal, FOV_vertical)

cam_Sty_0 = CameraSystem(camera_0, camera_1)
cam_Sty_1 = CameraSystem(camera_2, camera_3)
poses = []


def show_side_by_side(frame_0, frame_1):
    h0, w0 = frame_0.shape[:2]
    h1, w1 = frame_1.shape[:2]

    scale_0 = 480 / h0
    scale_1 = 480 / h1

    resized_0 = cv2.resize(frame_0, (int(w0 * scale_0), 480))
    resized_1 = cv2.resize(frame_1, (int(w1 * scale_1), 480))

    combined = np.hstack([resized_0, resized_1])
    cv2.imshow("Feeds", combined)

while True:
    poses = cam_Sty_0.getPos()
    poses.append(cam_Sty_1.getPos())
    unique_poses = []
    for item in poses:
        if item not in unique_poses:
            unique_poses.append(item)
    image = draw_overhead_map(unique_poses, [camera_0, camera_1, camera_2, camera_3])
    cv2.imshow("map", image)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    frame_0 = cam_Sty_0.getFrame()[0]
    frame_1 = cam_Sty_1.getFrame()[0]

    for i in unique_poses:
        frame_0 = poject_point(camera_0, i, frame_0)
        frame_1 = poject_point(camera_2, i, frame_1)
    show_side_by_side(frame_0, frame_1)

