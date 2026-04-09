import turtle
from config import FLOWER_COLOR, LEAF_COLOR, SPEED   # optional (if using config.py)

def draw_flower():
    # Create turtle object
    t = turtle.Turtle()
    t.speed(SPEED)

    # Move to position
    t.penup()
    t.left(90)
    t.forward(200)
    t.pendown()
    t.right(90)

    # 🌸 Flower Base
    t.fillcolor(FLOWER_COLOR)
    t.begin_fill()

    t.circle(10, 180)
    t.circle(25, 110)
    t.left(50)
    t.circle(60, 45)
    t.circle(20, 170)
    t.right(24)
    t.forward(30)
    t.left(10)
    t.circle(30, 110)
    t.forward(20)
    t.left(40)
    t.circle(90, 70)
    t.circle(30, 150)
    t.right(30)
    t.forward(15)
    t.circle(80, 90)
    t.left(15)
    t.forward(45)
    t.right(165)
    t.forward(20)
    t.left(155)
    t.circle(150, 80)
    t.left(50)
    t.circle(150, 90)

    t.end_fill()

    # 🌸 Petal 1
    t.left(150)
    t.circle(-90, 70)
    t.left(20)
    t.circle(75, 105)
    t.setheading(60)
    t.circle(80, 98)
    t.circle(-90, 40)

    # 🌸 Petal 2
    t.left(180)
    t.circle(90, 40)
    t.circle(-80, 98)
    t.setheading(-83)

    # 🌿 Leaf 1
    t.forward(30)
    t.left(90)
    t.forward(25)
    t.left(45)

    t.fillcolor(LEAF_COLOR)
    t.begin_fill()
    t.circle(-80, 90)
    t.right(90)
    t.circle(-80, 90)
    t.end_fill()

    t.right(135)
    t.forward(60)
    t.left(180)
    t.forward(85)
    t.left(90)
    t.forward(80)

    # 🌿 Leaf 2
    t.right(90)
    t.right(45)

    t.fillcolor(LEAF_COLOR)
    t.begin_fill()
    t.circle(80, 90)
    t.left(90)
    t.circle(80, 90)
    t.end_fill()

    t.left(135)
    t.forward(60)
    t.left(180)
    t.forward(60)
    t.right(90)
    t.circle(200, 60)

    # Finish
    turtle.done()