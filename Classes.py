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
        

class skis:
    skis = 10

    def __init__(self, skis_hourly_rate, skis_daily_rate, skis_weekly_rate):
        self.skis_hourly_rate = skis_hourly_rate
        self.skis_daily_rate = skis_daily_rate
        self.skis_weekly_rate = skis_weekly_rate

class snowboards:
    snowboards = 10

    def __init__(self, snowboard_hourly_rate, snowboard_daily_rate, snowboard_weekly_rate):
        self.snowboard_hourly_rate = snowboard_hourly_rate
        self.snowboard_daily_rate = snowboard_daily_rate
        self.snowboard_weekly_rate = snowboard_weekly_rate

# Rental Total Class

class rental_total(rental_info, skis, snowboards):

    _total_profit = 0.00
    _daily_ski_total = 0
    _daily_snowboard_total = 0
    
    
    def __init__(self, name, ID, rental_hours, front_rental_hours = 1, skis_quantity = 0, snowboards_quantity = 0, coupon_code = "", snowboard_hourly_rate = 10, snowboard_daily_rate = 40, snowboard_weekly_rate = 160, skis_hourly_rate = 15, skis_daily_rate = 50, skis_weekly_rate = 200):
        rental_info.__init__(self, name, ID, rental_hours)
        skis.__init__(self, skis_hourly_rate, skis_daily_rate, skis_weekly_rate)
        snowboards.__init__(self, snowboard_hourly_rate, snowboard_daily_rate, snowboard_weekly_rate)
        self.front_rental_hours = front_rental_hours
        self.skis_quantity = skis_quantity
        self.snowboards_quantity = snowboards_quantity
        self.coupon_code = coupon_code.upper()

    def ski_rental(self):
        if self.skis_quantity > skis.skis:
            raise Exception("Not enough skis available for rental")
        else:
            skis.skis -= self.skis_quantity

    def ski_return(self):
        skis.skis += self.skis_quantity

    def snowboard_rental(self):
        if self.snowboards_quantity > snowboards.snowboards:
            raise Exception("Not enough snowboards available for rental")
        else:
            snowboards.snowboards -= self.snowboards_quantity

    def snowboard_return(self):
        snowboards.snowboards += self.snowboards_quantity

    def calculate_prediction(self):
        # Calculate the predicted total cost based on the front rental hours and equipment quantities
        def calculate_skis_cost():
            hourly_rate = self.skis_hourly_rate
            daily_rate = self.skis_daily_rate
            weekly_rate = self.skis_weekly_rate
            front_hours = self.front_rental_hours
            if front_hours * hourly_rate > daily_rate:
                if front_hours / 24 * daily_rate > weekly_rate:
                    ski_rate = weekly_rate / 168 * weekly_rate
                else:
                    ski_rate = daily_rate / 24 * front_hours
            else:
                ski_rate = hourly_rate * front_hours
            return ski_rate * self.skis_quantity

        def calculate_snowboards_cost():
            hourly_rate = self.snowboard_hourly_rate
            daily_rate = self.snowboard_daily_rate
            weekly_rate = self.snowboard_weekly_rate
            front_hours = self.front_rental_hours
            if front_hours * hourly_rate > daily_rate:
                if front_hours / 24 * daily_rate > weekly_rate:
                    snowboard_rate = weekly_rate / 168 * weekly_rate
                else:
                    snowboard_rate = daily_rate / 24 * front_hours
            else:
                snowboard_rate = hourly_rate * front_hours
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
            hourly_rate = self.skis_hourly_rate
            daily_rate = self.skis_daily_rate
            weekly_rate = self.skis_weekly_rate

            if self.rental_hours * hourly_rate > daily_rate:
                if self.rental_hours / 24 * daily_rate > weekly_rate:
                    ski_rate = weekly_rate / 168 * weekly_rate
                else:
                    ski_rate = daily_rate / 24 * self.rental_hours
            else:
                ski_rate = hourly_rate * self.rental_hours
            return ski_rate * self.skis_quantity

        def calculate_snowboards_cost():
            hourly_rate = self.snowboard_hourly_rate
            daily_rate = self.snowboard_daily_rate
            weekly_rate = self.snowboard_weekly_rate
            if self.rental_hours * hourly_rate > daily_rate:
                if self.rental_hours / 24 * daily_rate > weekly_rate:
                    snowboard_rate = weekly_rate / 168 * weekly_rate
                else:
                    snowboard_rate = daily_rate / 24 * self.rental_hours
            else:
                snowboard_rate = hourly_rate * self.rental_hours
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
        if self.skis_quantity > 0:
            self._daily_ski_total += self.skis_quantity
        if self.snowboards_quantity > 0:
            self._daily_snowboard_total += self.snowboards_quantity
        return discounted_total_cost()

    def count_customers(self):
        return len(customer_info.customers_ID)