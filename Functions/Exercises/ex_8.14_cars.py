def make_car(manufacturer, brand, **car_info):
    car_info['manufacturer'] = manufacturer
    car_info['brand'] = brand
    return car_info

car_profile = make_car('volkswagen', 'passat', color='silver', year='2014')
print(car_profile)