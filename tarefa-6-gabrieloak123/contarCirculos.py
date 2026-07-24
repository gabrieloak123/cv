import numpy as np
import cv2
import sys

if len(sys.argv) == 1:
    lista = list(range(1, 9))
else:
    lista = [int(sys.argv[1])]

cores = [
    ('Vermelho', (0,0,255), np.array([0, 120, 70]), np.array([10, 255, 255])),
    ('Amarelo', (0,255,255), np.array([30, 130, 80]), np.array([35, 255, 255])),
    ('Verde', (0,255,0), np.array([55, 110, 80]), np.array([85, 255, 255])),
    ('Azul', (255,0,0), np.array([90, 90, 190]), np.array([120, 255, 255]))
]

for i in lista:
    img = cv2.imread(str(i) + '.jpg')

    grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    grey = cv2.medianBlur(grey, 5)

    circles = cv2.HoughCircles(
    grey,
    cv2.HOUGH_GRADIENT,
    dp=1,
    minDist=40,
    param1=100,
    param2=20,
    minRadius=15,
    maxRadius=70
    )

    print('Imagem ' + str(i) + ": ")
    print(len(circles[0]))

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    for nome, cor_bgr, low, high in cores:
        mask = cv2.inRange(hsv, low, high)

        circles_color = cv2.HoughCircles(
            mask,
            cv2.HOUGH_GRADIENT,
            dp=1,
            minDist=40,
            param1=100,
            param2=20,
            minRadius=15,
            maxRadius=70
        )

        print(f"\t{nome}: {len(circles_color[0])}")

        for (x, y, r) in circles_color[0]:
            cv2.circle(img, (int(x), int(y)), int(r), cor_bgr, 2)

    cv2.imwrite(f"c{i}.jpg", img)
