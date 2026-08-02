def main():    
    import Classes as classes

    customer1 = classes.rental_total("Bob", "ihdrtygubgvtoi", 3, 4)
    customer2 = classes.rental_total("Btrob", "ubgvtoi", 30, 6)
    customer1.calculate_actual_cost()
    customer2.calculate_actual_cost()


if __name__ == "__main__":
    main()