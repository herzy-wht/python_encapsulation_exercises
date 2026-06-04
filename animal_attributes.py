class Pet:
    def __init__(self, name, animal_type, age):
        self.__name = name
        self.__animal_type = animal_type
        self.__age = age

    def set_name(self, name):
        self.__name = name
    def set_animal_type(self, animal_type):
        self.__animal_type = animal_type
    def set_age(self, age):
        self.__age = age

    def get_name(self):
        return self.__name
    def get_animal_type(self):
        return self.__animal_type
    def get_age(self):
        return self.__age


class PetInfo:
    def input_info(self):
        print("Pet's info")
        name = input("Your Pet's name: ")
        animal_type = input("Your Pet's animal type: ")
        age = input("Your Pet's age: ")

        self.pet = Pet(name, animal_type, age)

    def show(self):
       print("Pet's info")
       print("\nYour Pet's Name:", self.pet.get_name(),
             "\nYour Pet's animal Type:", self.pet.get_animal_type(),
             "\nYour Pet's age:", self.pet.get_age())


info = PetInfo()
info.input_info()
info.show()

