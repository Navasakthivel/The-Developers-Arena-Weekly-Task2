# function call

def grade_calc(mark):
     if mark>=90:
          return "A","Excellent good job"
     elif mark>=80:
          return "B","Very Good ! keep it up"
     elif mark>=70:
          return "C","Good job"
     elif mark>=60:
          return "D","You passed"
     else:
          return "F","you Failed, try again"


# getting input from user

Student_name = input("Enter the name:")
mark = int(input("Enter the mark:"))
print("\n")

# checking mark

if 0<=mark<=100:
     grade , message = (mark)
else:
     print("the mark should be between 0 and 100")

# print statement

print(f"Student Name : {Student_name} ")
print(f"Mark : {mark}")
print(f"Grade : {grade}")
print(f"Message : {message}")