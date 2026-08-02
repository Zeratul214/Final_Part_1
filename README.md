# Final_Part_1
Class creation for final project
Zeratul Bryan
CPDM-120-400
A brief description of your design:
This was built as a general structure for almost any kind of rental product. The idea is to create an equipment_info object to feed into the other classes through main functions.
A list of your classes:
1. customer_info
2. rental_info
3. equipment_info
4. rental_total
A brief explanation of each class
1. Used to get the very basics of the customer information. It can list and count the total customers.
2. Used to get rental information that would be saved over time, even after the customer returns their equipment.
3. Used to create equipment to lend out. Able to set prices and will allow for cost calculations.
4. Used as the main calculation class, mostly filled up with numbers and information from previous classes for inventory and end calculations.
An explanation of the important properties and methods available to the application programmer
The inventory calculation is designed to work on a -+ system where when you have a customer take equipment, they will have a negative change to the quantity and then when they return equipment, it has a positive effect.
rental_prediction_total is used for the rental prediction calculation. It will use the other method it needs automatically.
total_rental_discounts os ised for the end calculation when the customer returns the equipment. It should also pull the method it needs automatically.

An explanation of where you used:
Encapsulation: My return date method which returns a value that is not accessable outside of itself.
Inheritance: Rental_Info inherits customer_info so that the rental informaiton of a customer stays tied to the customer ID
Polymorphism: Rental_Info has rental_date which uses a default of datetime.now() which can be changed if a different datetime is used.
Abstraction: The entire class page hiding all the details from the main program.
Instructions for running your testing file