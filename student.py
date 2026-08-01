#random number and sqrt
import random
import math

num = random.randint(1,100)
square_root = math.sqrt(num)
print(f"Random Number = {num} \n Square Root = {square_root} ")
#calcutating result
def cal_average(marks):
    average_marks= sum(marks) / len (marks)
    return average_marks

def find_grade (average):
    if(average >= 80):
        grade = "A"
        return grade
    elif(average>=60):
        grade = "B"
        return grade
    else:
        grade = "FAIL"
        return grade

def display_result(name,average,grade):
    print(f"Student Name: {name} \n  Average Marks: {average} \n Grade: {grade}")