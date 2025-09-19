import cv2

gambar = cv2.imread("images.png")
kanvas = cv2.imread("images.png")
kanvas[0:225,0:225] = (255,255,255)

def click_event(event, x, y, flags, param):
    global kanvas
    if event == cv2.EVENT_LBUTTONDOWN:
        kanvas[y-2:y+3, x-2:x+3] = (0, 0, 0)
        print(f"x={x}, y={y}")

    elif event == cv2.EVENT_RBUTTONDOWN:
        kanvas[y-4:y+5, x-4:x+5] = (255, 255, 255)

    
    display = cv2.addWeighted(gambar, 0.7, kanvas, 0.3, 0)
    cv2.imshow('Tracing', display)

cv2.namedWindow("Tracing", cv2.WINDOW_NORMAL)
cv2.setMouseCallback('Tracing', click_event)

cv2.waitKey(0)
cv2.imwrite("DRAW1.png", kanvas) 
cv2.destroyAllWindows()