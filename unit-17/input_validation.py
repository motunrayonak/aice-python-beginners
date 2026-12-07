score=float(input("Enter a score between 0 and 100: "))
while score <0 or score> 100:
    print("invalid score! please enter a value between 0 and 100")
    score=float(input("Enter a score between 0 and 100: "))

print(f"valid score received: {score}")
print("Thank you!")
