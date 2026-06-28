import cv2
import numpy as np

def draw_overhead_map(Humans, Cameras):
    canvas = np.zeros((600, 600, 3), dtype=np.uint8)
    world_range = 10.0  # the map shows -10 to +10 metres in both axes
    scale = 600 / (2 * world_range)

    for pos in Humans:
        x, y = pos[0], pos[1]  # ignore Z, this is top-down
        u = int((x + world_range) * scale)
        v = int((world_range - y) * scale)  # flip Y so +Y is up on screen
        cv2.circle(canvas, (u, v), 10, (0, 0, 255), 2)
    for pos in Cameras:
        x, y = pos[0], pos[1]  # ignore Z, this is top-down
        u = int((x + world_range) * scale)
        v = int((world_range - y) * scale)  # flip Y so +Y is up on screen
        cv2.circle(canvas, (u, v), 10, (255, 0, 0), 2)
    return canvas
'''
while True:
    img = draw_overhead_map([[0, 0, 0], [3, 4, 0], [-5, 2, 0]], [[0,0], [5,2]])
    cv2.imshow("map", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
'''