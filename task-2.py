import turtle
from math import sqrt


def pythagoras_tree(t: turtle.Turtle, length: float, level: int) -> None:
    MULTIPLIER = 1 / sqrt(2)
    ANGLE = 45

    if level == 0:
        return

    # 1) draw this branch
    t.forward(length)

    # 2) left subtree
    t.left(ANGLE)
    pythagoras_tree(t, length * MULTIPLIER, level - 1)
    t.right(ANGLE)

    # 3) right subtree
    t.right(ANGLE)
    pythagoras_tree(t, length * MULTIPLIER, level - 1)
    t.left(ANGLE)

    # 4) walk back to where this call started
    t.backward(length)


def ask_level() -> int:
    raw = input("Recursion level (from 1 till 10): ").strip()
    level = int(raw)
    return level


def draw(level: int) -> None:
    screen = turtle.Screen()
    screen.title(f"Pythagoras tree — depth {level}")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.left(90)
    t.penup()
    t.goto(0, -250)
    t.pendown()

    pythagoras_tree(t, 120.0, level)

    screen.mainloop()


if __name__ == "__main__":
    draw(ask_level())
