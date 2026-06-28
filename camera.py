import cv2
import numpy as np
from ultralytics import YOLO
import math

CONFIDENCE = 0.45
PERSON_CLASS = 0

class Camera():
    # add vison modle
    model = YOLO("yolov8n.pt")
    def __init__(self, Port, FOV_horizontal, FOV_vertical):
        self.cap = cv2.VideoCapture(Port)
        #add location, tilt, pan and roll trakcing
        self.location= [0,0,0] # x, y, z -> longitude, latitude, mounting hight
        # in radians
        self.tilt = 0
        self.pan = 0
        self.roll = 0
        # add location, tilt, pan and roll trakcing


        self.FOV_horizontal = FOV_horizontal
        self.FOV_vertical = FOV_vertical
    def getFrame(self):
        ret, frame = self.cap.read()
        if ret:
            return frame
        else:
            return None
    def read(self):
        rays = []
        ok, frame = self.cap.read()
        if ok == False:
            return None
        results = Camera.model.predict(frame, classes=[PERSON_CLASS], conf=CONFIDENCE, verbose=False)
        for result in results:
            for box in result.boxes:
                coords = box.xyxy[0]
                conf = box.conf[0]
                center = [(coords[0]+coords[2])/2, (coords[1]+coords[3])/2]
                dx = center[0] - frame.shape[1]/2
                dy = center[1] - frame.shape[0]/2

                angle_x = dx * (self.FOV_horizontal / frame.shape[1])
                angle_y = dy * (self.FOV_vertical / frame.shape[0])

                ray = np.array([np.cos(np.radians(angle_y)) * np.sin(np.radians(angle_x)),
                                np.cos(np.radians(angle_y)) * np.cos(np.radians(angle_x)),
                                -np.sin(np.radians(angle_y))])
                R_roll = np.array([[1,0,0],
                          [0, np.cos(self.roll), -np.sin(self.roll)],
                          [0,np.sin(self.roll), np.cos(self.roll)]])

                R_tilt = np.array([[np.cos(self.tilt), 0 , np.sin(self.tilt)],
                          [0,1,0],
                          [-np.sin(self.tilt), 0, np.cos(self.tilt)]])

                R_pan = np.array([[np.cos(self.pan), -np.sin(self.pan), 0],
                         [np.sin(self.pan), np.cos(self.pan), 0],
                         [0,0,1]])

                R =R_pan @ R_tilt @ R_roll
                world_ray = R @ ray

                rays.append(world_ray)
        return rays






