def calculate_average (score1 , score2 , score3):
    sum = score1 + score2 + score3
    average = sum/3
    if average >= 10:
        print("accepted")
    else:
        print("fail")

student_score1 = int(input("enter the student 1 score"))
student_score2 = int(input ("enter the student2 score"))
student_score3 = int(input("enter the student3 score"))
calculate_average(student_score1, student_score2, student_score3)