initial_height = float(input("Enter the initial height from which the ball is dropped (in feet: "))
bounciness_index = float(input("Enter the bounciness index (e.g., 0.6): "))
num_bounces = int(input("Enter the number of times the ball is allowed to bounce: "))

total_distance = initial_height
height = initial_height
bounce_count = 0
while bounce_count < num_bounces:
    bounce_height = height * bounciness_index
    total_distance = total_distance + bounce_height + bounce_height
    height = bounce_height
    bounce_count = bounce_count + 1

print("The total distance traveled by the ball is", round(total_distance, 2), "feet.")
    
                               
