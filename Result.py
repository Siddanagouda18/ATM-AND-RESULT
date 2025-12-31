Name=input("Enter the Student Name: ")
Marks1=int(input("Enter the Marks Of Maths: "))
Marks2=int(input("Enter the Marks of Physics: "))
Marks3=int(input("Enter the Marks of Programming: "))
Total=Marks1+Marks2+Marks3
Percentage=Total/3
if (Marks1 < 35 or Marks2 < 35 or Marks3 < 35):
    print("Fail")
else:
    print("Pass")

    if(Percentage >= 85):
        print("Distinction")
    elif(Percentage >= 75):
        print("Very Good")
    elif(Percentage >= 65):
        print("Good")
    elif(Percentage >= 55):
        print("Average")
    elif(Percentage >= 45):
        print("Pass")
    else:
        print("Fail")