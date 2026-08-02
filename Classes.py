# Classes for final project

# Importing datetime module
from datetime import datetime, timedelta

# Customer Info Class
class customer_info:

    customer_name = ""
    customer_ID = ""

    def __init__(self, name, ID):
        self.name = name
        self.ID = ID

    @property
    def name(self):
        return self.name
    @name.setter
    def name(self, name):
        if name is None or name == "":
            raise ValueError("Name cannot be empty")
        else:
            customer_info.customer_name = name

    @property
    def ID(self):
        return self.ID
    @ID.setter
    def ID(self, ID):
        if ID is None or ID == "":
            raise ValueError("ID cannot be empty")
        else:
            customer_info.customer_ID = ID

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