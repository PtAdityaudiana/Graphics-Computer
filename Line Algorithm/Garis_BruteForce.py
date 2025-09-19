import cv2

gambar = cv2.imread("images.png")
kanvas = cv2.imread("images.png")
kanvas[0:225, 0:225] = (255, 255, 255)

x1 = y1 = None

def brute_force_line(x1, y1, x2, y2, img):
    x = x1

    if x1 == x2:  
        step = 1 if y2 >= y1 else -1
        for y in range(y1, y2 + step, step):
            img[y, x1] = (0, 0, 0)
            print(f"({x1}, {y})")

    elif y1 == y2:  
        step = 1 if x2 >= x1 else -1
        for x in range(x1, x2 + step, step):
            img[y1, x] = (0, 0, 0)
            print(f"({x}, {y1})")

    else:  
        m = (y2 - y1) / (x2 - x1)
        step = 1 if x2 >= x1 else -1
        x = x1
        for i in range(x1, x2 + step, step):
            y = m * (x - x1) + y1
            ya = round(y)
            img[ya, x] = (0, 0, 0)
            x += step
            print(f"({x}, {ya})")

def click_event(event, x, y, flags, param):
    global x1, y1, kanvas
    if event == cv2.EVENT_LBUTTONDOWN:
        if x1 is None and y1 is None:
            x1, y1 = x, y
        else:
            x2, y2 = x, y
            brute_force_line(x1, y1, x2, y2, kanvas)
            display = cv2.addWeighted(gambar, 0.7, kanvas, 0.3, 0)
            cv2.imshow("Tracing", display)
            x1, y1 = None, None

cv2.namedWindow("Tracing", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("Tracing", click_event)

display = cv2.addWeighted(gambar, 0.7, kanvas, 0.3, 0)
cv2.imshow("Tracing", display)

cv2.waitKey(0)
cv2.imwrite("DRAW1.png", kanvas)
cv2.destroyAllWindows()