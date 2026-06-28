import numpy as np
import math


class CameraSystem:
    def __init__(self, camera_0, camera_1):
        self.camera_0 = camera_0
        self.camera_1 = camera_1
    def getFrames(self):
        frames = []
        frames.append(self.camera_0.getFrame())
        frames.append(self.camera_1.getFrame())
        return frames
    def getPos(self):
        rays_0 = self.camera_0.read()
        rays_1 = self.camera_1.read()
        if rays_0 is None or rays_1 is None:
            return None
        if len(rays_0) == 0 or len(rays_1) == 0:
            return None
        positions = []
        pos_A = np.array(self.camera_0.location)
        pos_B = np.array(self.camera_1.location)
        for ray_A, ray_B in zip(rays_0, rays_1):
            position = self.triandulate(pos_A, pos_B, ray_A, ray_B)
            if position is not None:
                positions.append(position)
        return positions

    def triandulate(self, pos_A, pos_B, ray_A, ray_B):
        w =pos_A - pos_B

        a = np.dot(ray_A, ray_A)
        b = np.dot(ray_A, ray_B)
        c = np.dot(ray_B, ray_B)
        d = np.dot(ray_A, w)
        e = np.dot(ray_B, w)

        denom = a*c - b*b
        if(abs(denom) < 0.01):
            return None
        t = (b*e - c*d)/denom
        s = (a*e - b*d)/denom

        point_A = pos_A + t * ray_A
        point_B = pos_B + s * ray_B
        midpoint = (point_A + point_B)/2
        return midpoint