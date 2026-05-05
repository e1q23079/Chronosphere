import numpy as np
import cv2
from .WorldDateTime import WorldTime

class Frame:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.data = np.zeros((height, width, 3), dtype=np.uint8)

    def clear(self):
        self.data = np.zeros((self.height, self.width, 3), dtype=np.uint8)

    def draw_date_time(self, date_str, time_str):
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.5
        color = (255, 255, 255)
        thickness = 1
        cv2.putText(self.data, f"Date: {date_str}", (10, 30), font, font_scale, color, thickness)
        cv2.putText(self.data, f"Time: {time_str}", (10, 60), font, font_scale, color, thickness)

    def draw_sky_color(self, time: WorldTime):

        if 3 <= time.hour < 7:
            color = (51, 153, 255)  # Sunrise
        elif 7 <= time.hour < 11:
            color = (235, 206, 135)  # Day
        elif 11 <= time.hour < 14:
            color = (102, 102, 255)  # Sunset
        else:
            color = (50, 20, 20)    # Night

        self.data[:] = color

    def render(self):
        return self.data