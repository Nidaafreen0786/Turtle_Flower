# Utility functions to make code reusable and clean

def move_up(t, distance):
    """Move turtle upward without drawing"""
    t.penup()
    t.left(90)
    t.forward(distance)
    t.right(90)
    t.pendown()


def move_to(t, x, y):
    """Move turtle to specific (x, y) position"""
    t.penup()
    t.goto(x, y)
    t.pendown()


def set_style(t, color, pensize=2):
    """Set turtle color and pen size"""
    t.color(color)
    t.pensize(pensize)


def draw_leaf(t, radius, angle, color):
    """Reusable leaf drawing function"""
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius, angle)
    t.left(90)
    t.circle(radius, angle)
    t.end_fill()


def draw_curve(t, radius, angle):
    """Draw smooth curve (helper for petals)"""
    t.circle(radius, angle)