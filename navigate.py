def main():
    # Prompt the user for a filename
    filename = input("Enter the filename: ")

    try:
        # Open the file and read lines into a list
        file = open(filename, 'r')
        lines = file.readlines()
        file.close()

        # Strip newline characters from each line
        lines = [line.strip() for line in lines]

        # Enter the navigation loop
        while True:
            print("\nThe file has", len(lines), "lines.")
            line_number = int(input("Enter a line number (o to quit): "))

            # Check for exit condition
            if line_number == 0:
                print("Exiting program.")
                break
            # Validate line number and print the corresponding line
            if 1 <= line_number <= len(lines):
                print("Line, line_number, ", lines[line_number - 1])
            else:
                print("Invalid line number. Please enter a number between 1 and", len(lines))

    except FileNotFoundError:
        print("File not found. Please check the filename and try again.")

# Run the main function
main()
