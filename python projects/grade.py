mark=int(input("TAMIL:"))
mark2=int(input("ENGLISH:"))
mark3=int(input("MATHS:"))
mark4=int(input("SCIENCE:"))
mark5=int(input("SOCIAL:"))

average=mark+mark2+mark3+mark4+mark5/5

if average>=35:
    print("NO Additional class is  required,You are good to go.")
else:
    print("Additional class is required.")
