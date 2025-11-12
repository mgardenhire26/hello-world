import turtle

def drawFractalLine(t, length, angle, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3.0
        drawFractalLine(t, length, angle, level -1)
        t.left(60)
        drawFractalLine(t, length, angle, level -1)
        t.right(120)
        drawFractalLine(t, length, angle, level - 1)
        t.left(60)
        drawFractalLine(t, length, angle, level - 1)

def drawkochSnowflake(t, length, level):
    for angle in [0, -120, 120]:
        drawFractalLine(t, length, angle, level)
        t.left(120)


if __name__ == "__main__":
    screen = turtle.Screen()
    t = turtle.Turtle()
    t.speed(0)

    drawkochSnowflake(t, 200, 2)

    screen.mainloop()
    
