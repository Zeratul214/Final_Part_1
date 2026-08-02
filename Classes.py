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
            raise Exception("Name cannot be empty")
        else:
            customer_info.customers_name.append(name)

    @property
    def ID(self):
        return self.ID
    @ID.setter
    def ID(self, ID):
        if ID is None or ID == "":
            ID = None
            raise Exception("ID cannot be empty")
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
        if not isinstance(rental_hours, int):
            raise TypeError("Rental hours must be an integer")
        if rental_hours <= 0:
            raise Exception("Rental hours cannot be empty or negative")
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
            raise Exception("Equipment type cannot be empty")
        else:
            equipment_info.equipment_type = equipment_type

    @property
    def hourly_rate(self):
        return self.hourly_rate
    @hourly_rate.setter
    def hourly_rate(self, hourly_rate):
        if hourly_rate is None or hourly_rate <= 0.0:
            hourly_rate = None
            raise Exception("Hourly rate cannot be empty or negative")

    @property
    def daily_rate(self):
        return self.daily_rate
    @daily_rate.setter
    def daily_rate(self, daily_rate):
        if daily_rate is None or daily_rate <= 0.0:
            daily_rate = None
            raise Exception("Daily rate cannot be empty or negative")

    @property
    def weekly_rate(self):  
        return self.weekly_rate
    @weekly_rate.setter
    def weekly_rate(self, weekly_rate):
        if weekly_rate is None or weekly_rate <= 0.0:
            weekly_rate = None
            raise Exception("Weekly rate cannot be empty or negative")

class skis(equipment_info):
    skis = 10

    def __init__(self, skis_hourly_rate = 15.00, skis_daily_rate = 50.00, skis_weekly_rate = 200.00):
        equipment_info.__init__(self, "Skis", skis_hourly_rate, skis_daily_rate, skis_weekly_rate)

class snowboards(equipment_info):
    snowboards = 10

    def __init__(self, snowboard_hourly_rate = 10.00, snowboard_daily_rate = 40.00, snowboard_weekly_rate = 160.00):
        equipment_info.__init__(self, "Snowboards", snowboard_hourly_rate, snowboard_daily_rate, snowboard_weekly_rate)

# Rental Total Class

class rental_total(rental_info, skis, snowboards):

    total_profit = 0.00
    

    def __init__(self, name, ID, rental_hours, front_rental_hours, skis_quantity = 0, snowboards_quantity = 0, skis_hourly_rate = 15.00, skis_daily_rate = 50.00, skis_weekly_rate = 200.00,snowboard_hourly_rate = 10.00, snowboard_daily_rate = 40.00, snowboard_weekly_rate = 160.00,  coupon_code = ""):
        rental_info.__init__(self, name, ID, rental_hours)
        skis.__init__(self, skis_hourly_rate, skis_daily_rate, skis_weekly_rate)
        snowboards.__init__(self, snowboard_hourly_rate, snowboard_daily_rate, snowboard_weekly_rate)
        self.front_rental_hours = front_rental_hours
        self.skis_quantity = skis_quantity
        self.snowboards_quantity = snowboards_quantity
        self.coupon_code = coupon_code.upper()
    

    @property
    def front_rental_hours(self):
        return self.front_rental_hours
    @front_rental_hours.setter
    def front_rental_hours(self, front_rental_hours):
        if front_rental_hours is None or front_rental_hours <= 0:
            front_rental_hours = None
            raise Exception("Front rental hours cannot be empty or negative. This is the number of hours the customer predicts they will need the equipment for.")

    @property
    def skis_quantity(self):
        return self.skis_quantity
    @skis_quantity.setter
    def skis_quantity(self, skis_quantity):
        if skis_quantity is None or skis_quantity <= 0:
            skis_quantity = None
            raise Exception("Quantity cannot be empty or negative")

    @property
    def snowboards_quantity(self):
        return self.snowboards_quantity
    @snowboards_quantity.setter
    def snowboards_quantity(self, snowboards_quantity):
        if snowboards_quantity is None or snowboards_quantity <= 0:
            snowboards_quantity = None
            raise Exception("Quantity cannot be empty or negative")

    def calculate_prediction(self):
        # Calculate the predicted total cost based on the front rental hours and equipment quantities
        def calculate_skis_cost():
            if self.front_rental_hours * self.skis_hourly_rate > self.skis_daily_rate:
                if self.front_rental_hours / 24 * self.skis_daily_rate > self.skis_weekly_rate:
                    ski_rate = self.skis_weekly_rate / 168 * self.skis_weekly_rate
                else:
                    ski_rate = self.skis_daily_rate / 24 * self.front_rental_hours
            else:
                ski_rate = self.skis_hourly_rate * self.front_rental_hours
            return ski_rate * self.skis_quantity

        def calculate_snowboards_cost():
            if self.front_rental_hours * self.snowboards_hourly_rate > self.snowboards_daily_rate:
                if self.front_rental_hours / 24 * self.snowboards_daily_rate > self.snowboards_weekly_rate:
                    snowboard_rate = self.snowboards_weekly_rate / 168 * self.snowboards_weekly_rate
                else:
                    snowboard_rate = self.snowboards_daily_rate / 24 * self.front_rental_hours
            else:
                snowboard_rate = self.snowboards_hourly_rate * self.front_rental_hours
            return snowboard_rate * self.snowboards_quantity

        def calculate_total_cost():
            total_cost = calculate_skis_cost() + calculate_snowboards_cost()
            return total_cost

        def discounted_cost():
            total_cost = calculate_total_cost()
            equipment_quantity = self.skis_quantity + self.snowboards_quantity
            if equipment_quantity <= 5 and equipment_quantity >= 3:
                total_cost *= 0.75
            if self.coupon_code[-3:] == "BBP":
                total_cost *= 0.90
            return total_cost
        return discounted_cost()

    def calculate_actual_cost(self):
        # Calculate the predicted total cost based on the actual rental hours and equipment quantities
        def calculate_skis_cost():
            if self.rental_hours * self.skis_hourly_rate > self.skis_daily_rate:
                if self.rental_hours / 24 * self.skis_daily_rate > self.skis_weekly_rate:
                    ski_rate = self.skis_weekly_rate / 168 * self.skis_weekly_rate
                else:
                    ski_rate = self.skis_daily_rate / 24 * self.rental_hours
            else:
                ski_rate = self.skis_hourly_rate * self.rental_hours
            return ski_rate * self.skis_quantity

        def calculate_snowboards_cost():
            if self.rental_hours * self.snowboards_hourly_rate > self.snowboards_daily_rate:
                if self.rental_hours / 24 * self.snowboards_daily_rate > self.snowboards_weekly_rate:
                    snowboard_rate = self.snowboards_weekly_rate / 168 * self.snowboards_weekly_rate
                else:
                    snowboard_rate = self.snowboards_daily_rate / 24 * self.rental_hours
            else:
                snowboard_rate = self.snowboards_hourly_rate * self.rental_hours
            return snowboard_rate * self.snowboards_quantity

        def calculate_total_cost():
            total_cost = calculate_skis_cost() + calculate_snowboards_cost()
            return total_cost

        def discounted_total_cost():
            total_cost = calculate_total_cost()
            equipment_quantity = self.skis_quantity + self.snowboards_quantity
            if equipment_quantity <= 5 and equipment_quantity >= 3:
                total_cost *= 0.75
            if self.coupon_code[-3:] == "BBP":
                total_cost *= 0.90
            return total_cost
        return discounted_total_cost()

    def count_customers(self):
        return len(customer_info.customers_ID)