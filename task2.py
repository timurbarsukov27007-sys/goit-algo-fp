from turtle import *

def tree(length, depth):
    if depth == 0:
        return

    forward(length)
    right(45)
    tree(length / 1.3, depth - 1)
    left(90)
    tree(length / 1.3, depth - 1)
    right(45)
    backward(length)


lvl = int(input("Depth: "))
speed(0)
hideturtle()
color("black")
penup()
goto(0, -250)
setheading(90)
pendown()
tree(120, lvl)
done()