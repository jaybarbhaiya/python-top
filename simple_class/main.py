# The 'class' keyword defines a class
class Microwave:
    # The '__init__' dunder method is the constructor that initializes the object's attributes
    def __init__(self, brand: str, power_saving: str):
        """Initializes the Microwave object with the given brand and power saving class."""
        self.brand = brand
        self.power_saving = power_saving

    # The 'def' keyword defines a method that belongs to the class
    def heat(self, food):
        """Heats the given food using the microwave."""
        print(
            f"Heating {food} using {self.brand} microwave with {self.power_saving} watts of power."
        )

    # The '__str__' dunder method defines the string representation of the object
    def __str__(self) -> str:
        return f"{self.brand} Microwave (Power saving class {self.power_saving})."

    # The '__repr__' dunder method defines the official string representation of the object
    def __repr__(self) -> str:
        return f"Micorwave(brand='{self.brand}', power_saving='{self.power_saving}')"


# Creating an instance of the Microwave class
samsung = Microwave("Samsung", "A")
print(samsung)  # This will call the __str__ method
print(repr(samsung))  # This will call the __repr__ method
samsung.heat("popcorn")  # This will call the heat method

# Creating another instance of the Microwave class
bosch = Microwave("Bosch", "B")
print(bosch)  # This will call the __str__ method
print(repr(bosch))  # This will call the __repr__ method
bosch.heat("pizza")  # This will call the heat method
