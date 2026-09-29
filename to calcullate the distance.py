import math

x = 0
y = 0

for i in range(4):
    direction = input("Enter direction: ")
    steps = int(input("Enter steps: "))

    if direction == "UP":
        y = y + steps
    elif direction == "DOWN":
        y = y - steps
    elif direction == "LEFT":
        x = x - steps
    elif direction == "RIGHT":
        x = x + steps

# Distance from (0,0)
distance = math.sqrt(x*x + y*y)

print("Current position:", x, y)
print("Distance:", round(distance))
