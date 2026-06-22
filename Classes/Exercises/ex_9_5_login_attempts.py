class User:
    def __init__(self, first_name, last_name, age):
        """ Initialize attributes to describe a User. """
        self.first = first_name
        self.last = last_name
        self.age = age
        self.full = first_name + " " + last_name
        self.login_attempts = 0

    def describe_user(self):
        """ Descrbing a User using there attributes. """
        print(f"User's first name: {self.first.title()}.")
        print(f"User's last name: {self.last.title()}.")
        print(f"User's age: {self.age}. years old")
    
    def greet_user(self):
        """ Display a personalized greeting message. """
        print(f"\nHello Mr./Mrs. {self.full.title()}, Welcome!. Login attempts reset succesfully")
    
    def increment_login_attempts(self):
        """ Track users login attempts."""
        self.login_attempts += 1
        
    def reset_login_attempts(self):
        """ Reset login attempts when max number is reached."""
        if self.login_attempts <= 4:
            self.login_attempts = 0
            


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

user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
print(user_1.login_attempts)
user_1.reset_login_attempts()
print(user_1.login_attempts)