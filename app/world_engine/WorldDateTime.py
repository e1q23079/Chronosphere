class WorldDate:

    day_of_week_list = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon"]
    day_of_week_days = 5

    def __init__(self, year: int, month: int, day: int, day_of_week: int = 1):
        self.year = year
        self.month = month
        self.day = day
        self.day_of_week = day_of_week

    def update(self):

        self.day += 1
        self.day_of_week = (self.day_of_week % self.day_of_week_days) + 1

        if self.day > 20:
            self.day = 1
            self.month += 1
        
        if self.month > 10:
            self.month = 1
            self.year += 1

    def get_day_of_week_string(self):
        return self.day_of_week_list[self.day_of_week - 1]

    def get_date_string(self):
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d} ({self.get_day_of_week_string()})"
    
class WorldTime:
    def __init__(self, hour: int, minute: int, second: int):
        self.hour = hour
        self.minute = minute
        self.second = second
    
    def update(self):
    
        self.second += 1
    
        if self.second >= 10:
            self.second = 0
            self.minute += 1
        
        if self.minute >= 10:
            self.minute = 0
            self.hour += 1
        
        if self.hour >= 15:
            self.hour = 0
            return True
        
        return False

    def get_time_string(self):
        return f"{self.hour:02d}:{self.minute:02d}:{self.second:02d}"