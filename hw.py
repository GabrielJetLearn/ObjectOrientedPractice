class Car:
    def __init__(self, brand, color, engine_type, preference):
        self.brand = brand
        self.color = color
        self._engine_type = engine_type   # protected with property
        self.preference = preference

    # Getter & Setter using @property
    @property
    def engine_type(self):
        return self._engine_type

    @engine_type.setter
    def engine_type(self, new_engine_type):
        self._engine_type = new_engine_type

    # Custom method to increase preference
    def increase_preference(self):
        self.preference += 1

    # Show car details
    def show(self):
        print(f"I am a {self.color} {self.brand} with a {self._engine_type} engine. Preference: {self.preference}")


# ----- Example usage -----
car1 = Car("Toyota", "red", "V6", 1)
car1.show()
car1.increase_preference()
print("Car1 engine type:", car1.engine_type)   # Getter
car1.engine_type = "Hybrid"                    # Setter
car1.show()

print("------")

car2 = Car("Tesla", "white", "Electric", 2)
car2.show()
car2.increase_preference()
car2.show()
