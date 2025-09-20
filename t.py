import turtle

# screen setup
turtle.Screen().bgcolor("black")
turtle.Screen().setup(600, 600)
turtle.shape("turtle")

# turtle setup
x = turtle.Turtle()
x.speed(0)

# extended rainbow color palette 🌈 (40+ colors)
colors = [
    "red", "firebrick", "darkred", "tomato", "orangered", "orange", "darkorange",
    "gold", "yellow", "khaki", "greenyellow", "chartreuse", "lime", "lawngreen",
    "springgreen", "mediumspringgreen", "seagreen", "green", "darkgreen",
    "turquoise", "mediumturquoise", "lightseagreen", "cyan", "aqua", "aquamarine",
    "skyblue", "deepskyblue", "dodgerblue", "royalblue", "blue", "mediumblue", "navy",
    "indigo", "darkviolet", "purple", "violet", "orchid", "magenta", "fuchsia",
    "deeppink", "hotpink", "pink", "lightpink"
]

# circular rainbow pattern
for i in range(300):
    x.color(colors[i % len(colors)])
    x.circle(100)       # draw a circle
    x.left(10)          # rotate for symmetry

turtle.done()
