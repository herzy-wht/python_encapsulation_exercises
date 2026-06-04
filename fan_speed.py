class Fan:
    slow = 1
    medium = 2
    fast = 3
    def __init__(self, speed, on, radius, color):
            self.__speed = speed
            self.__on = on
            self.__radius = radius
            self.__color = color

    def get_speed(self):
            return self.__speed

    def get_on(self):
            return self.__on

    def get_color(self):
            return self.__color

    def get_radius(self):
            return self.__radius

fan = Fan(Fan.slow, True, 5, "blue")