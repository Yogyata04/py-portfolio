def fact(num):
    if num == 1:
        return num
    else:
        return num*fact(num-1)


x = int(input("Enter a number :"))
if x < 0:
    print("Factorial does not exist for negative numbers")
elif x == 0:
    print("The factorial of 0 is 1")
else :
    print("The factorial of ", x, "is", fact(x))