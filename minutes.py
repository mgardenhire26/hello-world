# Program to calculate the number of minutes in a given number of years

def calculate_minutes(years):
    # Assume 1 year = 365 days
    minutes_per_year = 365 * 24 * 60
    return years * minutes_per_year

def main():
    try:
        years = int(input("Enter the number of years: "))
        minutes = calculate_minutes(years)
        print(f"There are {minutes} minutes in {years} years.")
    except ValueError:
        print("Please enter a valid integer for the number of years.")

if __name__ == "__main__":
    main()
