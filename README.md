# Final_Part_1
Class creation for final project
Zeratul Bryan
CPDM-120-400
A brief description of your design:
This was built as a general structure for almost any kind of rental product. The idea is to create an equipment_info object to feed into the other classes through main functions.
A list of your classes:
1. customer_info
2. rental_info
3. skis
4. snowboards
5. rental_total
A brief explanation of each class
1. Used to get the very basics of the customer information. It can list and count the total customers.
2. Used to get rental information that would be saved over time, even after the customer returns their equipment.
3/4. The equipment that is used in the rental shop
5. Used as the main calculation class, mostly filled up with numbers and information from previous classes for inventory and end calculations.
An explanation of the important properties and methods available to the application programmer
count_customers - counts the number of customer ID's in a list
calculate_actual_cost - caclculates cost of equipment when returned
calculate_prediction - calculates cost of equipment when first renting
snowboard_return - changes inventory when a customer returns equipment
snowboard_rental - changes inventory when a customer rents equipment
ski_return - changes inventory when a customer returns equipment
ski_rental - changes inventory when a customer rents equipment
rental_duration - calculates the duration of the rental
return_date - calculates the return date
customer_list - lists customers in order with name and id
count_customers - counts the number of names in a list

fill out customer objects using this format:
name, ID, rental_hours, front_rental_hours = 1, skis_quantity = 0, snowboards_quantity = 0, coupon_code = ""

An explanation of where you used:
Encapsulation: My return date method which returns a value that is not accessable outside of itself.
Inheritance: Rental_Info inherits customer_info so that the rental informaiton of a customer stays tied to the customer ID
Polymorphism: Rental_Info has rental_date which uses a default of datetime.now() which can be changed if a different datetime is used.
Abstraction: The entire class page hiding all the details from the main program.
Instructions for running your testing file