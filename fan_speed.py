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