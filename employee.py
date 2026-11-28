def employee_details(name, total_working_days, number_of_days_attended):
    return (f"Name: {name}\n"
            f"Total working days: {total_working_days}\n"
            f"Number of days attended: {number_of_days_attended}")


if __name__ == "__main__":
    name = input("Enter employee name: ")
    total_working_days = int(input("Enter total working days: "))
    number_of_days_attended = int(input("Enter days attended: "))

    print(employee_details(name, total_working_days, number_of_days_attended))