initial_population = 500
growth_rate = 2.0
growth_period = 6
total_hours = 12

# Calculate the number of growth cycles
cycles = total_hours // growth_period

# Initialize the population
population = initial_population

# Use a while loop to simulate population growth
counter = 0
while counter < cycles:
    population = population * growth_rate
    counter = counter + 1

# Display the predicted population
print("The predicted population after", total_hours, "hours is", int(population))
