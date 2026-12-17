def show_details(name, age, city):
    if age  < 18:
        print("Minor")
    elif  18<= age < 59:
        print("Adult")
    elif age >= 60:
        print("Senior citizen")

    print(f"city:{city.upper()}")

show_details("VED", 25, "KOP")    