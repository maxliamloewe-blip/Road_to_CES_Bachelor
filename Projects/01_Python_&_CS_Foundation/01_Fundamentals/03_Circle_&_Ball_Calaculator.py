# 03. Circle & Ball Calculator

import math

print("Circle")
print()
radius = float(input("Radius of circle: "))
print()
diameter = round(radius * 2,2)
circumfrence = round(radius * math.pi,2)
area_circle = round(radius ** 2 * math.pi,2)
print(f"Diameter: {diameter}, Circumfrence: {circumfrence}, Area: {area_circle}")
print()
print("Ball")
radius = float(input("Radius of ball: "))
print()
area_ball = round(4 * math.pi * radius ** 2,2)
volume = round(4 / 3 * math.pi * radius ** 3,2)
print(f"Area: {area_ball}, Volume: {volume}")
