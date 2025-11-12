"""
File: testinputfunctions.py

Defines a function for robust input of ints.
"""

def inputInt(prompt):
    """Guarantees that the user inputs an integer,
    using the given prompt. Returns the integer."""
    while True:
        theString = input(prompt)
        if theString.isdigit():
            return int(theString)
        else:
            print("Error: the input must consist only of digits")

def inputFloat(prompt):
    """Guarantees that the user inputs a valid floating-point number,
    using the given prompt. Returns the float."""
    while True:
        theString = input(prompt).strip()
        if theString.count('.') <= 1 and all(c.isdigit() or c == '.' for c in theString) and theString not in ['', '.']:
            if theString.startswith('.') and theString[1:].isdigit():
                return float('0' + theString)
            elif theString.endswith('.') and theString[:-1].isdigit():
                return float(theString + '0')
            elif theString.replace('.', '', 1).isdigit():
                return float(theString)
        print("Error: the input must be a valid floating-point number")

def main():
    n = inputInt("Please enter a number: ")
    print("You entered integer:", n)
    f = inputFloat("Please enter a float: ")
    print("You entered float:", f)

if __name__ == "__main__":
    main()
