# copyfile.py
# A simple file copy program

def main():
    # Prompt the user for the input and output file names
    inputFileName = input("Enter the name of the input file: ")
    outputFileName = input("Enter the name of the output file: ")

    try:
        # Open the input file for reading
        inputFile = open(inputFileName, 'r')
        # Read the contents of the input file
        contents = inputFile.read()
        # Close the input file
        inputFile.close()

        # Open the output file for writing
        outputFile = open(outputFileName, 'w')
        # Write the contents to the output file
        outputFile.write(contents)
        # Close the output file
        outputFile.close()

        print("File copied successfully.")

    except IOError:
        print("An error occurred while accessing the files.")

# Run the main function
main()
