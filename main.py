"""import student

name = input("Enter student name: ")

marks = []
for i in range(3):
    mark = float(input(f"Enter mark {i + 1}: "))
    marks.append(mark)

average = student.calculate_average(marks)
grade = student.find_grade(average)

student.display_result(name, average, grade)"""
import student

marks =[77,69,82,90]

name = input("enter your name")
average = student.cal_average(marks)
grade = student.find_grade(average)
student.display_result(name,average,grade)
