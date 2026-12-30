number = int(input("Enter first number :"))
number2 = int(input("Enter second number :"))
number3 = int(input("Enter third number :"))

# this is the program done to demonstrate the working of the conditional statement.
# if-elif-else ladder conditional statement is used to do the comparison. 

if (number>number2 or number>number3):
    print(number," is the greatest number among ",number2,", ",number3)

elif (number2>number or number2>number3):
    print(number2," is the greatest number among ",number,", ",number3)

else:
    print(number3," is the greatest number among ",number,", ",number2)