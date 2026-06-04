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

class DriveTest:
    car = Car(2026, "Tesla Model 3")
    def run(self):
        print("Drive Test")
        print("Accelerating: ")
        for i in range (5):
            DriveTest.car.accelerate()
            print("Current Speed: ", DriveTest.car.get_speed())

        print("Braking: ")
        for i in range (5):
            DriveTest.car.brake()
            print("Current Speed: ", DriveTest.car.get_speed())

test = DriveTest()
test.run()