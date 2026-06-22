def make_pizza(size,*toppings):
    """ Summerize the pizza we are making """
    print(f"\nMaking a {size}-inch pizza with the following toppings: ")
    for topping in toppings:
        print(f"-{topping.title()}")

make_pizza(12,'pepperoni')
make_pizza(8,'mushrooms', 'extra cheese', 'meat lovers')