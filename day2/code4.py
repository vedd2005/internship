def calculate_salary():
    basic_salary = float(input("Enter the basic salary: "))
    hra = 0.2 * basic_salary
    da = 0.5 * basic_salary
    gross_salary = basic_salary + hra + da

    if gross_salary <= 50000:
        bonus = 0.05 * gross_salary
    else:
        bonus = 0.1 * gross_salary


    final_salary = gross_salary + bonus
    print(f"basic_salary: Rs{basic_salary:.2f}")
    print(f"Gross salary: Rs{gross_salary:.2f}")
    print(f"Bonus: Rs{bonus:2f}")
    print(f"Final salary: Rs{final_salary:.2f}")

calculate_salary()