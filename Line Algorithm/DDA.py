x1, y1 = 2, 3
x2, y2 = 3, 16
dx = x2 - x1
dy = y2 - y1

if dx > dy:
    steps = dx
else:
    steps = dy

x_inc = dx / steps
y_inc = dy / steps

for i in range(steps + 1):
    x = round(x1 + i * x_inc)
    y = round(y1 + i * y_inc)
    #x = x1 + i * x_inc
    #y = y1 + i * y_inc
    print(f"({x}, {y})")