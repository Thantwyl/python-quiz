weight = int(input("enter your weight in kg : "))
height = int(input("enter your height in cm : "))*0.01
bmi = round(weight / (height**2), 2)  # round function is used to round a number to a specified number of decimal places or to the nearest integer. 

if bmi < 18.5:
    print(f'Your BMI is {bmi} and you are underweight.')
elif 18.5 <= bmi <25:
    print(f'Your BMI is {bmi} and you are healthy weight.')
elif 25 <= bmi <30:
    print(f'Your BMI is {bmi} and you are overweight.')
elif 30 <= bmi <35:
    print(f'Your BMI is {bmi} and you are obese.')
else:
    print(f'Your BMI is {bmi} and you are clinically obese.')
