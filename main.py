import turtle

# Step 1: Create the drawing window
screen = turtle.Screen()
screen.title("DrawBuddy")
screen.bgcolor("white")

# Step 2: Create the turtle pen
pen = turtle.Turtle()
pen.speed(6)
pen.pensize(3)
pen.color("blue")

# Step 3: Define what each key should do
def move_forward():
    pen.forward(20)


def move_backward():
    pen.backward(20)


def turn_counterclockwise():
    pen.left(20)


def turn_clockwise():
    pen.right(20)


def clear_drawing():
    pen.clear()
    pen.penup()
    pen.home()
    pen.pendown()

# Step 4: Connect the keys to the functions
screen.listen()
screen.onkeypress(move_forward, "w")
screen.onkeypress(move_backward, "s")
screen.onkeypress(turn_counterclockwise, "a")
screen.onkeypress(turn_clockwise, "d")
screen.onkeypress(clear_drawing, "c")

# Step 5: Keep the window open
screen.mainloop()
