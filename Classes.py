# Classes for final project

# Importing datetime module
from datetime import datetime, timedelta

# Customer Info Class
class customer_info:

    customers_name = []
    customers_ID = []

    def __init__(self, name, ID):
        self.name = name
        self.ID = ID

    @property
    def name(self):
        return self.name
    @name.setter
    def name(self, name):
        if name is None or name == "":
            name = None
            raise ValueError("Name cannot be empty")
        else:
            customer_info.customers_name.append(name)

    @property
    def ID(self):
        return self.ID
    @ID.setter
    def ID(self, ID):
        if ID is None or ID == "":
            ID = None
            raise ValueError("ID cannot be empty")
        else:
            customer_info.customers_ID.append(ID)

# Rental Info Class
class rental_info(customer_info):

    def __init__(self, name, ID, rental_date, return_date = timedelta(hours=0)):
        customer_info.__init__(self, name, ID)
        self.rental_date = rental_date
        self.return_date = return_date

    @property
    def rental_date(self):
        return self.rental_date
    @rental_date.setter
    def rental_date(self, rental_date):
        if rental_date is None or rental_date == "":
            rental_date = None
            raise ValueError("Rental date cannot be empty")
        else:
            rental_info.rental_date = rental_date
    
    @property
    def return_date(self):
        return self.return_date
    @return_date.setter
    def return_date(self, return_date):
        if return_date is not timedelta(hours=0):
            return_date = return_date.strftime("%Y-%m-%d %H:%M:%S")
            rental_info.return_date = return_date


class equipment_info:

    def __init__(self, equipment_type, hourly_rate, daily_rate, weekly_rate):
        self.equipment_type = equipment_type
        self.hourly_rate = hourly_rate
        self.daily_rate = daily_rate
        self.weekly_rate = weekly_rate

    @property
    def equipment_type(self):
        return self.equipment_type
    @equipment_type.setter
    def equipment_type(self, equipment_type):
        if equipment_type is None or equipment_type == "":
            equipment_type = None
            raise ValueError("Equipment type cannot be empty")
        else:
            equipment_info.equipment_type = equipment_type

    @property
    def hourly_rate(self):
        return self.hourly_rate
    @hourly_rate.setter
    def hourly_rate(self, hourly_rate):
        if hourly_rate is None or hourly_rate <= 0.0:
            hourly_rate = None
            raise ValueError("Hourly rate cannot be empty or negative")

    @property
    def daily_rate(self):
        return self.daily_rate
    @daily_rate.setter
    def daily_rate(self, daily_rate):
        if daily_rate is None or daily_rate <= 0.0:
            daily_rate = None
            raise ValueError("Daily rate cannot be empty or negative")

    @property
    def weekly_rate(self):  
        return self.weekly_rate
    @weekly_rate.setter
    def weekly_rate(self, weekly_rate):
        if weekly_rate is None or weekly_rate <= 0.0:
            weekly_rate = None
            raise ValueError("Weekly rate cannot be empty or negative")