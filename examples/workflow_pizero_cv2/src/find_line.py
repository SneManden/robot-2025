#!/usr/bin/env python3

import cv2
import numpy as np
import matplotlib.pyplot as plt

def canny(image):
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    gradient = cv2.Canny(blur, 50, 150)
    return gradient

def display_lines(image, lines):
    line_image = np.zeros_like(image)
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line.reshape(4)
            cv2.line(line_image, (x1, y1), (x2, y2), (255, 0, 0), 10)
    return line_image

def region_of_interest(image):
    height, width = image.shape
    print(f"width x height = {width} x {height}")
    polygons = np.array([
        [(100, height), (400, height), (240, 100)]
    ])
    mask = np.zeros_like(image)
    cv2.fillPoly(mask, polygons, 255)
    masked_image = cv2.bitwise_and(image, mask)
    return masked_image

filename = "black_line.jpg"
img = cv2.imread(filename)
smaller = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)

base_image = np.copy(smaller)
gradient_image = canny(base_image)
cropped_image = region_of_interest(gradient_image)

lines = cv2.HoughLinesP(cropped_image, 2, np.pi/180, 100, np.array([]), minLineLength=40, maxLineGap=5)

line_image = display_lines(base_image, lines)
combo_image = cv2.addWeighted(base_image, 0.8, line_image, 1, 1)

# Display with matplotlib
# plt.imshow(gradient)
# plt.show()

# Display & Wait for exit
cv2.imshow("I found lines!", combo_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
