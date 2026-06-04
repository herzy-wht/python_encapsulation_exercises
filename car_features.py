class Car:
    def __init__(self, year_model, make, speed=0):
        self.__year_model = year_model
        self.__make = make
        self.__speed = speed

    def get_speed(self):
        return self.__speed

    def accelerate(self):
        self.__speed += 5

    def brake(self):
        self.__speed -= 5

class Driver(Car):
    def __init__(self, year_model, make, speed=0, call):
        self._call = call
        Car.__init__(self, year_model, make, speed)

    def driver_call(self):
        print("Driver called")
        self.call = input("Accelerate or   ")
        if

    def current_speed(self):



