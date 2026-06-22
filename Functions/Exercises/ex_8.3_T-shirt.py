def make_shirt(size,message):
    """ Define a function to create a shirt with a message printed on it. """
    print(f"This is a {size} shirt that say's {message} on it.")

""" Positional Arguments"""
make_shirt('medium','"Eat, sleep, Hack"')

""" Key-value example """
make_shirt(message='"I <3 Dogs"', size='large')

