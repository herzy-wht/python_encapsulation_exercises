class Fan:
    slow = 1
    medium = 2
    fast = 3
    def __init__(self, speed = slow, on = False, radius = 5, color = "blue"):
            self.__speed = speed
            self.__on = on
            self.__radius = radius
            self.__color = color

    def get_speed(self):
        return self.__speed
    def get_on(self):
        return self.__on
    def get_radius(self):
        return self.__radius
    def get_color(self):
        return self.__color

    def set_speed(self, speed):
            self.__speed = speed

    def set_on(self, on):
            self.__on = on

    def set_color(self, color):
            self.__color = color

    def set_radius(self, radius):
            self.__radius = radius

class TestFan(Fan):
    def __init__(self):
        Fan.__init__(self)

    def first_object(self):
        self.set_speed(Fan.slow)
        self.set_on(True)
        self.set_color("yellow")
        self.set_radius(10)

        print("first object")
        print("Speed: ", self.get_speed)
        print("On: ", self.get_on)
        print("Color: ", self.get_color)
        print("Radius: ", self.get_radius)

    def second_object(self):
        self.set_speed(Fan.slow)
        self.set_on(False)
        self.set_color("blue")
        self.set_radius(5)

        print("second object")
        print("Speed: ", self.get_speed)
        print("On: ", self.get_on)
        print("Color: ", self.get_color)
        print("Radius: ", self.get_radius)

test = TestFan()
print(test.first_object())
print(test.second_object())