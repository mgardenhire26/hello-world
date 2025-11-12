# circle.py
import turtle
import math

def drawCircle(t, center_x, center_y, radius):
    # Move turtle to the starting point of the circlee
    t.penup()
    t.setpos(center_x, center_y - radius)
    t.pendown()

    # Calculate the distance to more for each step
    step_distance = 2.0 * math.pi * radius / 120.0

    # Draw the circle by turning 3 degrees and moving the calculated distance 120 times
    [t.forward(step_distance) or t.left(3) for _ in range(120)]

t = turtle.Turtle()
drawCircle(t, 0, 0, 100)
turtle.update()
turtle.done()



