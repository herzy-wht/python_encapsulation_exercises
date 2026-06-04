class Fan:
    slow = 1
    medium = 2
    fast = 3
    def __init__(self, speed = slow, on = False, radius = 5, color = "blue"):
            self.__speed = speed
            self.__on = on
            self.__radius = radius
            self.__color = color

    def show(self):
        print("Speed: ", self.__speed, "\nOn: ", self.__on, "\nRadius: ",
              self.__radius, "\ncolor", self.__color)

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

fan = Fan()
print("Default")
fan.show()

print("\n1st Object")
fan.set_speed(Fan.fast)
fan.set_on(True)
fan.set_color("yellow")
fan.set_radius(10)
fan.show()

print("\n2nd Object")
fan.set_speed(Fan.medium)
fan.set_on(False)
fan.set_color("blue")
fan.set_radius(5)
fan.show()

