def main():    
    import Classes as classes

    customer1 = classes.rental_total("Bob", "ihdrtygubgvtoi", 3, 4)
    customer2 = classes.rental_total("Btrob", "ubgvtoi", 30, 6)
    customer1.calculate_actual_cost()
    customer2.calculate_actual_cost()
    customer1.calculate_prediction()
    customer2.calculate_prediction()
    customer1.ski_rental()
    customer2.ski_rental()
    customer1.snowboard_rental()
    customer2.snowboard_rental()
    customer1.ski_return()
    customer2.ski_return()
    customer1.snowboard_return()
    customer2.snowboard_return()
    customer1.rental_duration()
    customer2.rental_duration()
    customer1.return_date()
    customer2.return_date()
    customer1.customer_list()
    customer2.customer_list()


if __name__ == "__main__":
    main()