import numpy as np
import cv2
def poject_point(camera, world_point, frame):
    world_point = np.array(world_point)
    cam_pos = np.array(camera.location)
    diff = world_point - cam_pos

    R_roll = np.array([[1, 0, 0],
                       [0, np.cos(camera.roll), -np.sin(camera.roll)],
                       [0, np.sin(camera.roll), np.cos(camera.roll)]])

    R_tilt = np.array([[np.cos(camera.tilt), 0, np.sin(camera.tilt)],
                       [0, 1, 0],
                       [-np.sin(camera.tilt), 0, np.cos(camera.tilt)]])

    R_pan = np.array([[np.cos(camera.pan), -np.sin(camera.pan), 0],
                      [np.sin(camera.pan), np.cos(camera.pan), 0],
                      [0, 0, 1]])

    R = R_pan @ R_tilt @ R_roll
    local = R.T @ diff
    angle_x = np.degrees(np.arctan2(local[0], local[1]))
    angle_y = np.degrees(np.arctan2(-local[2], local[1]))
    frame_width = frame.shape[1]
    frame_height = frame.shape[0]

    u = int(frame_width / 2 + angle_x * (frame_width / camera.FOV_horizontal))
    v = int(frame_height / 2 + angle_y * (frame_height / camera.FOV_vertical))

    cv2.circle(frame, (u, v), 15, (0, 0, 255), 2)  # orange ring
    cv2.circle(frame, (u, v), 3, (0, 0, 255), -1)  # filled center dot

    return frame


