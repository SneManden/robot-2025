#!/usr/bin/env python3

import cv2

filename = "black_line.jpg"

img = cv2.imread(filename, cv2.IMREAD_COLOR)

print(f"Opened file '{filename}' with dimensions {img.shape}")

img = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("Line!", img_gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
