# Classes for final project

# Importing datetime module
from datetime import datetime, timedelta

# Customer Info Class
class customer_info:

    # Class variables to store customer names and IDs
    customers_name = []
    customers_ID = []

    def __init__(self, name, ID):
        self.name = name
        self.ID = ID

    # Property and setter for name and ID with validation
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

    # Method to count the number of customers and list their names and IDs
    def count_customers(self):
        return len(customer_info.customers_name)

    def customer_list(self):
        for i in range(len(customer_info.customers_name)):
            print("Customer Name:", customer_info.customers_name[i], "Customer ID:", customer_info.customers_ID[i])
        return

# Rental Info Class
class rental_info(customer_info):

    def __init__(self, name, ID, rental_hours, rental_date = datetime.now()):
        customer_info.__init__(self, name, ID)
        self.rental_date = rental_date
        self.rental_hours = rental_hours

    # Property and setter for rental hours with validation
    @property
    def rental_hours(self):
        return self.rental_hours
    @rental_hours.setter
    def rental_hours(self, rental_hours):
        if rental_hours is int and rental_hours <= 0:
            rental_hours = None
            raise ValueError("Rental hours cannot be empty or negative")
        else:
            rental_info.rental_hours = rental_hours * -1

    # Method to calculate return date and rental duration in hours
    def return_date(self):
        return_date = self.rental_date + timedelta(hours=self.rental_hours)
        print("Return date:", return_date)
        return return_date

    def rental_duration(self):
        rental_delta = self.rental_date - self.return_date()
        rental_duration = rental_delta.total_seconds() / 3600
        return rental_duration

# Equipment Info Class
class equipment_info(rental_info):

    def __init__(self, name, ID, rental_hours, equipment_type, quantity, hourly_rate, daily_rate, weekly_rate, front_rental_hours, rental_date = datetime.now()):
        rental_info.__init__(self, name, ID, rental_hours, rental_date)
        self.equipment_type = equipment_type
        self.quantity = quantity
        self.hourly_rate = hourly_rate
        self.daily_rate = daily_rate
        self.weekly_rate = weekly_rate
        self.front_rental_hours = front_rental_hours

    # Property and setter for equipment type, quantity, and rates with validation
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
    def quantity(self):
        return self.quantity
    @quantity.setter
    def quantity(self, quantity):
        if quantity is None or quantity <= 0:
            quantity = None
            raise ValueError("Quantity cannot be empty or negative")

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

    @property
    def front_rental_hours(self):
        return self.front_rental_hours
    @front_rental_hours.setter
    def front_rental_hours(self, front_rental_hours):
        if front_rental_hours is None or front_rental_hours <= 0:
            front_rental_hours = None
            raise ValueError("Front rental hours cannot be empty or negative")