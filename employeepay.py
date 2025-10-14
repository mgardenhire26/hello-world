# Program to calculate an employee's total weekly pay

def calculate_weekly_pay(hourly_wage, regular_hours, overtime_hours):
    regular_pay = hourly_wage * regular_hours
    overtime_pay = overtime_hours * (1.5 * hourly_wage)
    total_pay = regular_pay + overtime_pay
    return total_pay

def main():
    try:
        hourly_wage = float(input("Enter hourly wage: "))
        regular_hours = float(input("Enter total regular hours: "))
        overtime_hours = float(input("Enter total overtime hours: "))

        total_pay = calculate_weekly_pay(hourly_wage, regular_hours, overtime_hours)
        print(f"Total weekly pay is: ${total_pay:.2f}")
    except ValueError:
        print("Please enter valid numeric inputs.")

if __name__ == "__main__":
    main()
