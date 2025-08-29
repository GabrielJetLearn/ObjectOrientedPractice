class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def introduce(self):
        print("Hi, my name is {}. I am {} years old and I live in {}."
              .format(self.name, self.age, self.city))
        
    def aging(self):
        self.age += 10
        print("After 10 years, I will be {} years old".format(self.age))



# Create multiple people
person1 = Person("Shivani", 30, "Mumbai")
person2 = Person("Arjun", 25, "Delhi")
person3 = Person("Maya", 40, "Bangalore")

# Call introduce method
person1.introduce()
person2.introduce()
person3.introduce()

person1.aging()
person2.aging()
person3.aging()