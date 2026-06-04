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
    pet = Pet("", "", 0)
    def input_info(self):
        print("Pet's info")
        PetInfo.pet.set_name(input("Your Pet name: "))
        PetInfo.pet.set_animal_type(input("Your Pet animal type: "))
        PetInfo.pet.set_age(input("Your Pet age: "))

    def show(self):
       print("Pet's info")
       print("\nYour Pet's Name:", PetInfo.pet.get_name(),
             "\nAnimal Type:", PetInfo.pet.get_animal_type(),
             "\nAge:", PetInfo.pet.get_age())


info = PetInfo()
info.input_info()
info.show()

