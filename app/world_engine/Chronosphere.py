import time
import cv2
from .FictionalWorld import World
from .FrameView import Frame

class Chronosphere:
    def __init__(self, width: int, height: int):
        self.frame = Frame(width, height)
        
    def set_date_time(self, year: int, month: int, day: int = 1, hour: int = 0, minute: int = 0, second: int = 0):
        self.world = World(year, month, day, hour, minute, second)

    def get_frame(self):
        
        if not self.frame or not self.world:
            return None
            
        self.world.update()
        # print(f"Current World Date: {self.world.date.get_date_string()} | Current World Time: {self.world.time.get_time_string()}")
        
        time.sleep(1)
        self.frame.clear()

        self.frame.draw_sky_color(self.world.time)
        self.frame.draw_date_time(self.world.date.get_date_string(), self.world.time.get_time_string())
        
        ret, jpeg = cv2.imencode('.jpg', self.frame.render())
        
        if ret:
            return  jpeg.tobytes()
        else:
            return None
