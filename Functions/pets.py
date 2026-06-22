def describe_pet(animal_type, pet_name):
    """ Display a pets information. """
    print(f'\nI have a {animal_type}.')
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('dog','odin')

""" We can call the function as many times as we liked with different parameter values. """

describe_pet('cat','luna')
describe_pet('hamster','jerry')

""" Order matters in Positional Arguments. """
""" The name and type are reversed in the next function calling. """
describe_pet('odin','dog')

""" There is also keyword arguments. """
""" There are arguments in that have a name-value and always come in pairs. """

describe_pet(pet_name='odin',animal_type='dog')

""" By assigning the value to the argument we can place the parameters in which ever order we like. """
""" Just be sure to use the same names as the functions. """

