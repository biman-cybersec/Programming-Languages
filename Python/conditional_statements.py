number1 = int(input("Enter first number :"))
number2 = int(input("Enter second number :"))
number3 = int(input("Enter third number :"))

# this is the program done to demonstrate the working of the conditional statement.
# if-elif-else ladder conditional statement is used to do the comparison. 

if (number1>number2 and number1>number3):
    print(number1," is the greatest number among ",number1,", ",number2,", ",number3,".")

elif (number2>number1 and number2>number3):
    print(number2," is the greatest number among ",number1,", ",number2,", ",number3,".")

else:
    print(number3," is the greatest number among ",number1,", ",number2,", ",number3,".")