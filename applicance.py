# Parent class for all household appliances
class Appliance:

    # Initialise the appliance's details
    def __init__(self, brand, power, hours_used):
        self.__brand = brand
        self.__power = power
        self.__hours_used = hours_used

    # Return the appliance brand
    def get_brand(self):
        return self.__brand

    # Calculate electricity consumption in kWh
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

        # Return the appliance type
        def get_appliance_type(self):
            return "Television"

        # Child class representing a fan
        class Fan(Appliance):

            # Return the appliance type
            def get_appliance_type(self):
                return "Fan"


