""" To create a function we define it by def before the name of our function."""
""" Once define we indent and everything within that indentation is the BODY of our function and will be run once we call the functino"""

def greetings():
    """Displays a simple greeting message."""
    print('Hello World, this is my first function in python!!.')

""" Calling our function is as simple as by putthing the name of it."""

greetings()

print()

""" To pass information we add it within the () of our function by giving it a variable or argument."""
""" Here that argument is our users name."""
def greet_user(username):
    """Display a simple greeting. Passing a paramater/argument"""
    print(f"Hello, {username.title()}!")

greet_user('jurgen')