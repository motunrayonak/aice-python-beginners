score=float(input("Enter student's score: "))
if score >=80:
    grade = "A"
elif score >=70:
    grade ="B"
elif score >=60:
    grade ="C"
elif score >= 50:
    grade ="D"
else:
    grade ="F"

print("student's final grade is:", grade)
