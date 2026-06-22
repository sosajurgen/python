def make_shirt(size='large', message='I Love Python'):
    print(f'This is a {size} shirt that says "{message}." ')

""" Default Values """
make_shirt()

""" Positional Value for size """
make_shirt('Medium')

""" Positional Values for both arguments """
make_shirt('Small', "I get it now!")