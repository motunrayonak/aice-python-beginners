scores=[85,45,72,30,90,60]
total=0
passed=0
failed=0

print("STUDENT PERFORMANCE REPORT")
print("-------")
for score in scores:
    total +=score
    if score >=70:
        grade ="A"
    elif score >=60:
        grade ="B"
    elif score >=50:
        grade ="C"
    elif score >=40:
        grade ="D"
    else: 
        grade ="F"
        if score >=50:
            passed +=1
        else:
            failed +=1

print (f"score:{score}|Grade:{grade}")
average=total/len(scores)
print("-------")
print (f"Total students:{len(scores)}")
print(f"passed students:{passed}")
print(f"Failed students:{failed}")
print(f"Average score:{average:.2f}")
            
