class Restaurant:
    """ Simple attempt to model a restaurant. """
    def __init__(self, name, cuisine):
        """ Initialize restaurant attributes. """
        self.name = name
        self.cuisine = cuisine
        self.number_served = 0
    
    def describe_restaurant(self):
        """ Method describing the name and cuisine type of the restaurant. """
        print(f"Restaurant's name: {self.name.title()}")
        print(f"Cuisine type: {self.cuisine.title()}")

    def open_restaurant(self):
        """ Simulate a message with the name and type. """
        print(f'{self.name.title()} is now serving, "{self.cuisine}" style food.')

    def set_number_served(self, guest):
        """ Set the number of customers served."""
        self.number_served = guest
    
    def increment_number_served(self, served):
        """ Increment the number of customers served by a given amount."""
        if served >= 0:
            self.number_served += served

    def display_number_served(self):
        """ Display how many customers have been served. """
        print(f"{self.name.title()} has served: {self.number_served} guests.")

restaurant = Restaurant('cali', 'asian')

restaurant.describe_restaurant()
restaurant.open_restaurant()

# Access attributes value directly
print(restaurant.number_served)

# Modify attribute value directly
restaurant.number_served = 10
print(restaurant.number_served)

# Modify the attributes number via a method
restaurant.set_number_served(15)
restaurant.display_number_served()

# Increment value through a method
restaurant.increment_number_served(135)
restaurant.display_number_served()