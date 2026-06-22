class Restaurant:
    """ Simple attempt to model a restaurant. """
    def __init__(self, name, cuisine):
        """ Initialize restaurant attributes. """
        self.name = name
        self.cuisine = cuisine
    
    def describe_restaurant(self):
        """ Method describing the name and type of the restaurant. """
        print(f"Restaurant's name: {self.name.title()}")
        print(f"Cuisine type: {self.cuisine.title()}")

    def open_restaurant(self):
        """ Simulate a message with the name and type. """
        print(f'{self.name.title()} is now serving, "{self.cuisine}" style food.')

restaurant_1 = Restaurant('cali', 'asian')
restaurant_2 = Restaurant("Charlie's", 'italian')
restaurant_3 = Restaurant('momo', 'mexican')

restaurant_1.describe_restaurant()
restaurant_1.open_restaurant()
print()
restaurant_2.describe_restaurant()
print()
restaurant_3.describe_restaurant()