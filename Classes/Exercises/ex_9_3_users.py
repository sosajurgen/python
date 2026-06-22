class User:
    def __init__(self, first_name, last_name, age):
        """ Initialize attributes to describe a User. """
        self.first = first_name
        self.last = last_name
        self.age = age
        self.full = first_name + " " + last_name

    def describe_user(self):
        """ Descrbing a User using there attributes. """
        print(f"User's first name: {self.first.title()}.")
        print(f"User's last name: {self.last.title()}.")
        print(f"User's age: {self.age}. years old")
    
    def greet_user(self):
        """ Display a personalized greeting message. """
        print(f"\nHello Mr./Mrs. {self.full.title()}, Welcome!. ")

user_1 = User('nadia', 'zuniga', 24 )
user_2 = User('ruben', 'medina', 34)
user_3 = User('jurgen', 'sosa', 31)
print()
user_1.describe_user()
user_1.greet_user()
print()
user_2.describe_user()
user_2.greet_user()
print()
user_3.describe_user()
user_3.greet_user()