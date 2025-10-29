import turtle
turtle.Screen().bgcolor("yellow")
turtle.Screen().setup(600,600)

polygon=turtle.Turtle()
side=5
angle=144
for i in range(side):
    polygon.forward(100)
    polygon.right(angle)
turtle.done()