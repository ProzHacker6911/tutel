import turtle
import colorsys
import time  # for controlling animation speed

# screen setup
turtle.Screen().bgcolor("black")
turtle.Screen().setup(600, 600)
turtle.shape("turtle")

# turtle setup
x = turtle.Turtle()
x.speed(0)  # 0 = fastest drawing speed

# generate smooth rainbow gradient (360 hues)
colors = []
num_colors = 360
for i in range(num_colors):
    hue = i / num_colors
    r, g, b = colorsys.hsv_to_rgb(hue, 1, 1)
    colors.append((r, g, b))

turtle.colormode(1.0)

# infinite rotating rainbow mandala with adjustable speed
i = 0
running = True
while running:
    x.color(colors[i % num_colors])
    x.circle(100)
    x.left(10)
    i += 1
    time.sleep(0.000000000001)  # controls speed (smaller = faster, bigger = slower)
