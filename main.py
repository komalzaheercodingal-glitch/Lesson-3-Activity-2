height = float(input("Enter your Height in cm : "))
weight = float(input("Enter your Weight in KGs : "))

BMI = weight/ (height/100)**2

print("Your BMI is : ", BMI)

if BMI <= 18.4:
    print("You are underweight")
elif BMI <= 24.9:
    print("You have Healthy Weight")
elif BMI <= 29.9:
    print("You are OverWeight")
elif BMI <= 34.9:
    print("You are severly OverWeight")
elif BMI <= 39.9:
    print("You are Obese")