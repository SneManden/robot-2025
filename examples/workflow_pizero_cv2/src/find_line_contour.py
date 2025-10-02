#!/usr/bin/env python3

import cv2
import numpy as np
import matplotlib.pyplot as plt

raw_image = cv2.imread("black_line.jpg")

# Returns a black/white image where primary contours like the line is completely white and rest is black
def prepare_image(image, threshold_value = 75, line_color = "black"):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (9, 9), 0)
    threshold_type = cv2.THRESH_BINARY_INV if line_color == "black" else 0
    _, threshold = cv2.threshold(blurred, threshold_value, 255, threshold_type)
    return threshold

# Applies a triangular mask to the image to cancel out all parts of the image outside the triangle.
# This is to remove non-line contours, in the corners of the image for example.
def region_of_interest(image):
    height, width = image.shape
    
    bottom = height - 50
    bottom_left = (int(width/4), bottom)
    bottom_right = (int(3*width/4), bottom)
    top = (int(width/2), int(height/4))
    polygons = np.array([
        [bottom_left, bottom_right, top]
    ])

    mask = np.zeros_like(image)
    cv2.fillPoly(mask, polygons, 255)
    masked_image = cv2.bitwise_and(image, mask)
    return masked_image

def find_line_contour(image):
    contours, hierarchy = cv2.findContours(image, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    if len(contours) == 0:
        return (None, None)
    main_contour = max(contours, key=lambda cont: cv2.contourArea(cont))
    return main_contour, hierarchy

def split_image(image, parts: int):
    height, width = image.shape[:2]
    part_height = int(height / parts)
    crop_part = lambda i: image[i*part_height:(i+1)*part_height, 0:width]
    return [crop_part(i) for i in range(parts)]
