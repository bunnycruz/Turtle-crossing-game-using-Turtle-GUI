from turtle import Turtle, Screen ,color
timmy = Turtle()
timmy.shape("turtle")
myscreen = Screen()
timmy.color("red") 
timmy.width(5)
for steps in range(18):
    if steps == 18:
        break
    else:
        for i in range(6):
            for c in ('blue', 'red', 'green'):
                timmy.color(c)
                timmy.right(10)
                timmy.forward(100)
                timmy.right(90)
        break
timmy.home()
timmy.color("black")
timmy.left(90) 
timmy.forward(100)
timmy.write("__I am done hehehe", font=("Arial", 16, "normal"))


myscreen.exitonclick()