# 03. Circle & Ball Calculator

import math

print("Circle")
print()
radius = float(input("Radius of circle: "))
print()
diameter = radius * 2 
circumfrence = radius * math.pi
area_circle = radius ** 2 * math.pi
print(f"Diameter: {diameter}, Circumfrence: {circumfrence}, Area: {area_circle}")
print()
print("Ball")
radius = float(input("Radius of ball: ")
print()
area_ball = 4 * math.pi * radius ** 2
volume = 4 / 3 * math.pi * radius ** 3
print(f"Area: {area_ball}, Volume: {volume}")
