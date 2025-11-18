print("welcome to simple calculator")
print("select operation")
print("1.addition(+)")
print("2.subtraction(-)")
print("3.multiplication(*)")    
print("4.division(/)")

chioce = input("enter choice(1/2/3/4):")

# get two numbers
num1 = float(input("enter first number:"))
num2 = float(input("enter second number:"))

if chioce == '1':
    print(num1,"+",num2,"=",num1+num2)
elif chioce == '2':
    print(num1,"-",num2,"=",num1-num2)
elif chioce == '3':
    print(num1,"*",num2,"=",num1*num2)
elif chioce == '4':
    print(num1,"/",num2,"=",num1/num2)
else:
    print("invalid input")






