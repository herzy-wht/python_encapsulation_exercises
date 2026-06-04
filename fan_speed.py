class Fan:
    slow = 1
    medium = 2
    fast = 3
    def __init__(self, speed = slow, on = False, radius = 5, color = "blue"):
            self.__speed = speed
            self.__on = on
            self.__radius = radius
            self.__color = color

    def set_speed(self, speed):
            self.__speed = speed

    def set_on(self, on):
            self.__on = on

    def set_color(self, color):
            self.__color = color

    def set_radius(self, radius):
            self.__radius = radius

fan = Fan()

class TestFan(Fan):
    def __init__(self):
        Fan.__init__(self)

    def first_object(self):
        Fan.set_speed(self.slow)
        Fan.set_on(True)
        Fan.set_color("red")
        Fan.set_radius(5)

        print("first object")
        print("Speed: ", self.__speed)
        print("On: ", self.__on)
        print("Color: ", self.__color)
        print("Radius: ", self.__radius)

    def second_object(self):
        Fan.set_speed(self.slow)
        Fan.set_on(True)
        Fan.set_color("red")
        Fan.set_radius(5)

        print("second object")
        print("Speed: ", self.__speed)
        print("On: ", self.__on)
        print("Color: ", self.__color)
        print("Radius: ", self.__radius)

test = TestFan()
print(test.first_object())
print(test.second_object())