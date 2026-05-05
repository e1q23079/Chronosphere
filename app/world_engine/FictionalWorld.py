from .WorldDateTime import WorldDate, WorldTime

class World:
    def __init__(self, year: int, month: int, day: int, hour: int, minute: int, second: int):
        self.date  = WorldDate(year, month, day)
        self.time  = WorldTime(hour, minute, second)

    def update(self):

        day_changed = self.time.update()

        if day_changed:
            self.date.update()