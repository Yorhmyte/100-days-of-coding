students_height = input("Input a list of student height ").split()
for n in range(0, len(students_height)):
    students_height[n] = int(students_height[n])
print(students_height)

total_heights = 0
for height in students_height:
    total_heights += height
print(total_heights)

number_students = 0
for students in students_height:
    number_students += 1
print(number_students)

average = total_heights / number_students
print(round(average))