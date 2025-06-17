import math
def paint_cal(height, width, cover):
    area = (height * width)
    num_of_can = math.ceil(area / coverage)
    print(f"You will need {num_of_can}")

test_h = int(input("Enter height of wall: "))
test_w = int(input("Enter the width of wall: " ))
coverage = 5
paint_cal(height=test_h, width=test_w, cover=coverage)
