# python classes and objects

class Ai_Ml_Engineer:

    def __init__(self,class_number, class_timing, class_days):
        self.class_number = class_number
        self.class_timing = class_timing
        self.class_days = class_days
        print("class is being intiated")

    def number_of_students(self):
        return f"there are {self.class_number}  students"

    def timing(self):
        return f"class timing is {self.class_timing}"

    def days(self):
        return f"runs {self.class_days}"