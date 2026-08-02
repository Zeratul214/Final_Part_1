def main():    
    from datetime import datetime, timedelta
    from py_compile import main
    import Classes as classes

    # Testing datetime module
    print(datetime.now())
    print(datetime.now() - timedelta(hours=-4))

    # Trying to format the datetime object
    now = datetime.now()
    print(now.strftime("%Y-%m-%d %H:%M:%S"))

    customer1 = classes.rental_info("John Doe", "12345", 60)
    classes.rental_info.rental_duration(customer1)

if __name__ == "__main__":
    main()