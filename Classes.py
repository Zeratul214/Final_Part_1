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
        _return_date = self.rental_date + timedelta(hours=self.rental_hours)
        print("Return date:", _return_date)
        return _return_date

    def rental_duration(self):
        _rental_delta = self.rental_date - self.return_date()
        rental_duration = _rental_delta.total_seconds() / 3600
        return rental_duration

# Equipment Info Class
class equipment_info:

    def __init__(self, equipment_type, hourly_rate, daily_rate, weekly_rate):
        self.equipment_type = equipment_type
        self.hourly_rate = hourly_rate
        self.daily_rate = daily_rate
        self.weekly_rate = weekly_rate
        

    # Property and setter for equipment type, and rates with validation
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

    



class rental_total(rental_info, equipment_info):

    def __init__(self, name, ID, rental_hours, equipment_type, hourly_rate, daily_rate, weekly_rate, front_rental_hours, quantity, coupon_code = ""):
        rental_info.__init__(self, name, ID, rental_hours)
        equipment_info.__init__(self, equipment_type, hourly_rate, daily_rate, weekly_rate)
        self.front_rental_hours = front_rental_hours
        self.quantity = quantity
        self.coupon_code = coupon_code.upper()


    @property
    def front_rental_hours(self):
        return self.front_rental_hours
    @front_rental_hours.setter
    def front_rental_hours(self, front_rental_hours):
        if front_rental_hours is None or front_rental_hours <= 0:
            front_rental_hours = None
            raise ValueError("Front rental hours cannot be empty or negative. This is the number of hours the customer predicts they will need the equipment for.")

    @property
    def quantity(self):
        return self.quantity
    @quantity.setter
    def quantity(self, quantity):
        if quantity is None or quantity <= 0:
            quantity = None
            raise ValueError("Quantity cannot be empty or negative")

        # Method to calculate the initial and final rental cost based on front rental hours and rates
    def initial_rental_prediction(self):
        if self.front_rental_hours * self.hourly_rate >= self.daily_rate:
            if (self.front_rental_hours / 24) * self.daily_rate >= self.weekly_rate:
                initial_rental_prediction = self.front_rental_hours * self.weekly_rate
            else:
                initial_rental_prediction = self.front_rental_hours * self.daily_rate
        else:
            initial_rental_prediction = self.front_rental_hours * self.hourly_rate
        return initial_rental_prediction
    
    def rental_prediction_total(self):
        prediction_total = self.initial_rental_prediction() * self.quantity
        if self.quantity >= 3 and self.quantity <= 5:
            prediction_total *= 0.75
        if self.coupon_code[-3:] == "BBP":
            prediction_total *= 0.9
        return prediction_total

    def total_rental_cost(self):
        if self.rental_duration() * self.hourly_rate >= self.daily_rate:
            if (self.rental_duration() / 24) * self.daily_rate >= self.weekly_rate:
                total_rental_cost = self.rental_duration() * self.weekly_rate
            else:
                total_rental_cost = self.rental_duration() * self.daily_rate
        else:
            total_rental_cost = self.rental_duration() * self.hourly_rate
        return total_rental_cost
    
    def total_rental_discounts(self):
        rental_total = self.total_rental_cost() * self.quantity
        if self.quantity >= 3 and self.quantity <= 5:
            rental_total *= 0.75
        if self.coupon_code[-3:] == "BBP":
            rental_total *= 0.9
        return rental_total

    def count_customers(self):
        return len(customer_info.customers_ID)