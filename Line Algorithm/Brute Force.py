x1, y1 = 2, 3
x2, y2 = 3, 16
x = x1

if x1 == x2:
    if y2 >= y1:
        step = 1
    else:
        step = -1
        
    for i in range(y1, y2 + step, step):
        print(f"({x1}, {i})")
    
elif y1 == y2:
    if x2 >= x1:
        step = 1
    else:
        step = -1
        
    for i in range(x1, x2 + step, step):
        print(f"({i}, {y1})")
        
else:
    m = (y2 - y1) / (x2 - x1)
    if x2 >= x1:
        step = 1
    else:
        step = -1
     
    for i in range(x1, x2 + step, step):
        y = m * (x - x1) + y1
        ya = round(y)
        print(f"({x}, {ya})")
        x += step
       