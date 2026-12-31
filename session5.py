## python classes and objects
 
class Ai_Ml_Engineer:

    def __init__(self,class_number, class_timing, class_days):
        self.class_number = class_number
        self.class_timing = class_timing
        self.class_days = class_days
        print("class is being initialted")
        print(self.number_of_students())

    def number_of_students(self):
        return f"there are {self.class_number} students"

    def timing(self):
        return f"class timing is {self.class_timing}"

    def days(self):
        return f"runs {self.class_days}"

class Ai_Ml_Engineers:

    def __init__(self,class_number, class_timing, class_days):
        self.class_number = class_number
        self.class_timing = class_timing
        self.class_days = class_days
        print("class is being initialted")
        print(self.number_of_students())

    def number_of_students(self):
        return f"there are {self.class_number} students"

    def timing(self):
        return f"class timing is {self.class_timing}"

    def days(self):
        return f"runs {self.class_days}"

## write a class named Hispital_Management_System
## write method also fill in the blank methods
## try creating object in your terminal and run the class
## checkin the code of session 5 in your branch