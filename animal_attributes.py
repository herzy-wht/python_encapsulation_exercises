class Pet:
    def __init__(self, name, animal_type, age):
        self.name = name
        self.animal_type = animal_type
        self.age = age

    def set_name(self, name):
        self.name = name
    def set_animal_type(self, animal_type):
        self.animal_type = animal_type
    def set_age(self, age):
        self.age = age

    def get_name(self):
        return self.name
    def get_animal_type(self):
        return self.animal_type
    def get_age(self):
        return self.age


class PetInfo:
    def input_info(self):
        print("Pet's info")
        name = input("Your Pet's name: ")
        animal_type = input("Your Pet's animal type: ")
        age = input("Your Pet's age: ")

        Pet.set_name(name)
        Pet.set_animal_type(animal_type)
        Pet.set_age(age)

    def show(self):
       print("Pet's info")
       print("\nYour Pet's Name:", Pet.get_name, "\nYour Pet's animal Type:", Pet.get_animal_type, "\nYour Pet's age:", Pet.get_age )

pet = Pet(Pet.get_name, Pet.get_animal_type, Pet.get_age)
info = PetInfo()
info.show()

