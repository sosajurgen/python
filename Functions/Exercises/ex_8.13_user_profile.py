def build_profile(first, last, **user_info):
    """ Build a dictionary containing evertyhing we know about a user. """
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('Jurgen', 'Sosa', location='San Diego', field='Cybersecurity', level='Beginner')

print(user_profile)