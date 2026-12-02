# Parent class for all household appliances
class Appliance:

    # Initialise the appliance's details using validation setters
    def __init__(self, brand, power, hours_used):
        self.__brand = brand
        self.__power = 0
        self.__hours_used = 0
        self.set_power(power)
        self.set_hours_used(hours_used)

    # Return the appliance brand
    def get_brand(self):
        return self.__brand

    # Return power rating in watts
    def get_power(self):
        return self.__power

    # Safely update power rating (must be positive)
    def set_power(self, power):
        if power <= 0:
            raise ValueError("Power (W) must be greater than 0.")
        self.__power = power

    # Return daily hours used
    def get_hours_used(self):
        return self.__hours_used

    # Safely update hours used (must be between 0 and 24)
    def set_hours_used(self, hours_used):
        if hours_used < 0 or hours_used > 24:
            raise ValueError("Hours used must be between 0 and 24.")
        self.__hours_used = hours_used

    # Calculate daily electricity consumption in kWh
    def calculate_usage(self):
        return (self.__power * self.__hours_used) / 1000

    # Turn the appliance on
    def turn_on(self):
        return f"{self.__brand} is now on"

    # Turn the appliance off
    def turn_off(self):
        return f"{self.__brand} is now off"

    # Return the general appliance type
    def get_appliance_type(self):
        return "General Appliance"


# Child class representing a television
class TV(Appliance):

    # Return the television type (polymorphism)
    def get_appliance_type(self):
        return "Television"


# Child class representing a fan
class Fan(Appliance):

    # Return the fan type (polymorphism)
    def get_appliance_type(self):
        return "Fan"